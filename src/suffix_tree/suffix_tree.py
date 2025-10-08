"""
SuffixTree class
"""

import copy
from typing import Any, Optional

from .metric import node_probability_accepted
from .node import Node


class SuffixTree:
    def __init__(self, root: Node, max_depth: int = 64):
        self._max_depth = max_depth
        self.root = root
        # Ensure the computed depth of the provided root does not exceed the configured max.
        assert (
            self.max_depth <= self._max_depth
        ), "Max depth of the tree is greater than max_depth"

    @property
    def num_nodes(self) -> int:
        def count_nodes(node: Node) -> int:
            return 1 + sum(count_nodes(child) for child in node.children)

        return count_nodes(self.root)

    @property
    def values_and_counts(self) -> list[tuple[Any, int]]:
        def get_values_and_counts(node: Node) -> list[tuple[Any, int]]:
            # Build a flat list without quadratic concatenation overhead.
            items: list[tuple[Any, int]] = [(node.value, node.count)]
            for child in node.children:
                items.extend(get_values_and_counts(child))
            return items

        return get_values_and_counts(self.root)

    @property
    def score(self) -> float:
        def _sum_probabilities(node: Node) -> float:
            return node_probability_accepted(node) + sum(
                _sum_probabilities(child) for child in node.children
            )

        return _sum_probabilities(self.root)

    @property
    def max_depth(self) -> int:
        def _max_depth(node: Node) -> int:
            if not node.children:
                return 0
            return 1 + max(_max_depth(child) for child in node.children)

        return _max_depth(self.root)

    def __str__(self):
        return f"SuffixTree(values_and_counts={self.values_and_counts})"

    def most_likely_sequence(self) -> list[Any]:
        """
        Find the most likely sequence from the tree.
        """
        sequence = []
        node = self.root
        while True:
            if not node.is_root():
                sequence.append(node.value)
            children = node.children
            if not children:
                break
            else:
                probabilities = [node_probability_accepted(child) for child in children]
                max_probability = max(probabilities)
                node = children[probabilities.index(max_probability)]
        return sequence

    def expand(self, max_spec: int, node: Node | None = None) -> "SuffixTree":
        """
        Expand the tree from the given node and return a new
        tree with at most max_spec nodes.

        :param max_spec: The maximum number of nodes in the expanded tree.
        :param node: The node to expand from. If None, the root node is used.
        :return: A new tree with at most max_spec nodes.
        """
        root_node = node or self.root
        T = [root_node]
        best_child_leaf = (None, 0)  # (Node, D_max)
        while len(T) < max_spec:
            unique_ids = [node.unique_id for node in T]
            for node in T:
                children = node.children
                probabilities = [
                    (
                        node_probability_accepted(child)
                        if child.unique_id not in unique_ids
                        else 0
                    )
                    for child in children
                ]
                if probabilities:
                    max_probability = max(probabilities)
                    best_child_leaf = (
                        children[probabilities.index(max_probability)],
                        max_probability,
                    )
                    if max_probability > best_child_leaf[1]:
                        best_child_leaf = (
                            children[probabilities.index(max_probability)],
                            max_probability,
                        )
            T.append(best_child_leaf[0])
            best_child_leaf = (None, 0)
        tree = SuffixTree.from_subtree(T, root_node=root_node)
        return tree

    def match_pattern(self, suffix: list[Any]) -> Node | None:
        """
        Find the branch of the tree that contains the given suffix.

        :param suffix: The suffix to match.
        :return: The last node of the branch that contains the suffix,
            or None if no such node exists.
        """
        if not suffix:
            return None
        start, *end = suffix
        for start_match in self.root.search(start):
            node = start_match
            nodes_to_explore = node.children
            suffix_iter = iter(end)
            while True:
                try:
                    element = next(suffix_iter)
                except StopIteration:
                    return node
                for node in nodes_to_explore:
                    if node.value == element:
                        nodes_to_explore = node.children
                        break
                else:
                    break
        return None

    def generate_candidate(
        self, sequence: list[Any], max_pattern_size: int, max_spec_factor: int = 1
    ) -> Optional["SuffixTree"]:
        """
        Generate the best candidate suffix tree from the given sequence.

        :param sequence: The sequence to generate the candidate suffix tree from.
        :param max_pattern_size: The maximum size of the pattern to generate the candidate suffix tree from.
        :param max_spec_factor: The factor to multiply the maximum number of nodes in the candidate suffix tree by.
        :return: The best candidate suffix tree.
        """
        best_subtree = (None, 0.0)  # (SuffixTree | None, score)
        for i in range(1, max_pattern_size):
            suffix = sequence[-i:]
            node = self.match_pattern(suffix)
            if node is None:
                continue
            # the longer the pattern size, the more nodes we can expand the tree by
            subtree = self.expand(max_spec=max_spec_factor * i, node=node)
            score = subtree.score
            if score >= best_subtree[1]:
                best_subtree = (subtree, score)
        return best_subtree[0]

    @classmethod
    def from_sequences(
        cls, sequences: list[list[int]], max_spec: int = 64
    ) -> "SuffixTree":
        """
        Create a suffix tree from a list of sequences.

        :param sequences: The list of sequences to create a suffix tree from.
        :param max_spec: The maximum depth of the suffix tree.
        :return: A new suffix tree.
        """
        root = Node(value=None, parent=None)
        for sequence in sequences:
            current_node = root
            for i, token in enumerate(sequence):
                node = current_node.add_child(Node(value=token, parent=current_node))
                current_node = node
                if i == max_spec - 1:
                    break
        return cls(root, max_depth=max_spec)

    @classmethod
    def from_subtree(
        cls, nodes: list[Node], root_node: Node | None = None, max_depth: int = 64
    ) -> "SuffixTree":
        """
        Create a suffix tree from a list of nodes.
        It ids of all the nodes and uses them to prune the copy of the original "supertree" to retain only the nodes with the given unique ids.

        :param max_depth: The maximum depth of the suffix tree.
        :param nodes: The list of nodes to create a suffix tree from.
        :param root_node: The root node of the suffix tree. If None, the root node is the root of the original "supertree".
        :return: A new suffix tree.
        """
        unique_ids = [node.unique_id for node in nodes]
        root = root_node or next((node for node in nodes if node.is_root()), None)
        assert root is not None, "No root node found in the set of nodes"
        new_root = copy.deepcopy(root).prune(unique_ids)
        return cls(new_root, max_depth=max_depth)


