import pytest


@pytest.fixture
def simple_suffix_tree_suffix():
    return [
        "t",
        "o",
        "c",
    ]


def test_tree(simple_suffix_tree):
    tree = simple_suffix_tree
    assert set(tree.values_and_counts) == {
        (None, 1),
        ("b", 5),
        ("e", 2),
        ("a", 1),
        ("r", 1),
        ("l", 1),
        ("l", 1),
        ("i", 1),
        ("d", 1),
        ("u", 2),
        ("l", 1),
        ("l", 1),
        ("y", 1),
        ("s", 3),
        ("e", 1),
        ("l", 1),
        ("l", 1),
        ("t", 2),
        ("o", 2),
        ("c", 1),
        ("k", 1),
        ("p", 1),
    }


def test_expand(simple_suffix_tree, max_spec=4):
    tree = simple_suffix_tree.expand(max_spec=max_spec)
    assert tree.num_nodes == max_spec
    assert set(tree.values_and_counts) == {(None, 1), ("b", 5), ("e", 2), ("a", 1)}


def test_match_pattern(simple_suffix_tree, simple_suffix_tree_suffix):
    node = simple_suffix_tree.match_pattern(simple_suffix_tree_suffix)
    assert node is not None
    assert node.value == simple_suffix_tree_suffix[-1]


def test_generate_candidate(simple_suffix_tree, simple_suffix_tree_suffix):
    candidate = simple_suffix_tree.generate_candidate(
        sequence=simple_suffix_tree_suffix, max_pattern_size=3
    )
    assert candidate is not None
    assert candidate.num_nodes == 2
    assert set(candidate.values_and_counts) == {(None, 1), ("c", 1), ("k", 1)}


def test_max_depth(simple_suffix_tree):
    assert simple_suffix_tree.max_depth == 5  # root -> b -> e -> a -> r
