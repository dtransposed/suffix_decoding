import uuid
from collections.abc import Generator
from typing import Any, Optional


class Node:
    """
    Represents a node in a suffix tree.
    """

    def __init__(self, value: Any | None, parent: Optional["Node"], count: int = 1):
        self.unique_id = uuid.uuid4()
        self.value = value
        self.parent = parent
        self.count = count
        self.children: list[Node] = []

    def add_child(self, child: "Node") -> "Node":
        """
        Adds a child to the node.

        If the child with the same value already exists, it increments the count of the existing child
        and returns the existing child.
        Otherwise, it adds the child to the node and returns the new child.
        """
        assert (
            child.parent == self
        ), f"Child node must have this node (unique_id={self.unique_id}) as parent"
        for existing_child in self.children:
            if existing_child.value == child.value:
                existing_child.count += 1
                return existing_child
        self.children.append(child)
        return child

    def search(self, item: Any) -> Generator["Node", None, None]:
        """
        Depth-first search iterator for all nodes in this subtree whose value equals item.
        Yields each matching node.
        """
        if self.value == item:
            yield self
        for child in self.children:
            yield from child.search(item)

    def prune(self, unique_ids: list[uuid.UUID]) -> Optional["Node"]:
        """
        Prune this node's subtree in-place to retain only nodes whose unique_id is in
        unique_ids or are ancestors of retained nodes.

        Returns this node if it should be retained (itself is in unique_ids or it has
        any retained children); otherwise returns None.
        """
        pruned_children: list[Node] = []
        for child in self.children:
            pruned_child = child.prune(unique_ids)
            if pruned_child is not None:
                pruned_children.append(pruned_child)
        self.children = pruned_children

        if (self.unique_id in unique_ids) or len(self.children) > 0:
            return self
        return None

    def get_child(self, item: Any) -> Optional["Node"]:
        """
        Returns the child with the given value.
        If no child with the given value exists, returns None.
        """
        for child in self.children:
            if child.value == item:
                return child
        return None

    def is_root(self) -> bool:
        return self.parent is None or self.value is None

    def __str__(self):
        return f"Node(value={self.value})"

    def __repr__(self):
        indent = "  "

        def pretty(node, level=0):
            s = f"{indent * level}Node(value={node.value}, count={node.count})"
            if node.children:
                s += "[\n"
                s += ",\n".join(pretty(child, level + 1) for child in node.children)
                s += f"\n{indent * level}]"
            return s

        return pretty(self)


