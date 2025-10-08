import copy
import uuid

import pytest

from suffix_tree.node import Node
from suffix_tree.suffix_tree import SuffixTree


def test_add_child_existing():
    node = Node(value=None, parent=None)
    node.add_child(Node(value=1, parent=node))
    node.add_child(Node(value=1, parent=node))
    assert node.children[0].value == 1
    assert node.children[0].count == 2
    assert len(node.children) == 1


def test_add_child_new():
    node = Node(value=None, parent=None)
    node.add_child(Node(value=1, parent=node))
    node.add_child(Node(value=2, parent=node))
    assert node.children[0].value == 1
    assert node.children[0].count == 1
    assert node.children[1].value == 2
    assert node.children[1].count == 1
    assert len(node.children) == 2


def test_add_child_invalid_parent():
    node = Node(value=None, parent=None)
    node.add_child(Node(value=1, parent=node))
    child_node = Node(value=2, parent=Node(value=3, parent=node))
    with pytest.raises(AssertionError):
        node.add_child(child_node)


def test_search_multiple(simple_suffix_tree):
    node = simple_suffix_tree.root
    assert len(list(node.search("l"))) == 6


def test_search_unique(simple_suffix_tree):
    node = simple_suffix_tree.root
    assert len(list(node.search("r"))) == 1


def test_search_none(simple_suffix_tree):
    node = simple_suffix_tree.root
    assert len(list(node.search("z"))) == 0


def test_prune_one_id(simple_suffix_tree):
    unique_id = simple_suffix_tree.root.get_child("b").get_child("u").unique_id
    _root = copy.deepcopy(simple_suffix_tree.root)
    _root = _root.prune([unique_id])
    assert set(SuffixTree(_root).values_and_counts) == {(None, 1), ("b", 5), ("u", 2)}


def test_prune_multiple_ids(simple_suffix_tree):
    unique_ids = [
        simple_suffix_tree.root.get_child("b").get_child("u").unique_id,
        simple_suffix_tree.root.get_child("s").get_child("t").unique_id,
    ]
    _root = copy.deepcopy(simple_suffix_tree.root)
    _root = _root.prune(unique_ids)
    assert set(SuffixTree(_root).values_and_counts) == {
        (None, 1),
        ("b", 5),
        ("u", 2),
        ("s", 3),
        ("t", 2),
    }


def test_prune_one_unknown_id(simple_suffix_tree):
    _root = copy.deepcopy(simple_suffix_tree.root)
    _root = _root.prune([uuid.uuid4()])
    assert _root is None


def test_prune_multiple_ids_with_unknown_ids(simple_suffix_tree):
    unique_ids = [
        simple_suffix_tree.root.get_child("b").get_child("u").unique_id,
        uuid.uuid4(),
    ]
    _root = copy.deepcopy(simple_suffix_tree.root)
    _root = _root.prune(unique_ids)
    assert set(SuffixTree(_root).values_and_counts) == {(None, 1), ("b", 5), ("u", 2)}
