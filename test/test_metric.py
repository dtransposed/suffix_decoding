from suffix_tree.metric import node_probability_accepted, node_probability_observed
from suffix_tree.suffix_tree import SuffixTree


def test_node_probability_observed():
    sequences = [
        "bear",
        "bell",
        "bid",
        "bull",
        "buy",
        "sell",
        "stock",
        "stop",
    ]

    tree = SuffixTree.from_sequences(sequences)
    node = tree.root.children[0].children[0]

    node_p_obs = node_probability_observed(node)
    assert node_p_obs == 0.4


def test_node_probability_accepted():
    sequences = [
        "bear",
        "bell",
        "bid",
        "bull",
        "buy",
        "sell",
        "stock",
        "stop",
    ]

    tree = SuffixTree.from_sequences(sequences)
    node_p_acc = node_probability_accepted(tree.root)
    assert node_p_acc == 1
    node_p_acc = node_probability_accepted(tree.root.children[0])
    assert node_p_acc == 5 / 8
    node_p_acc = node_probability_accepted(tree.root.children[0].children[0])
    assert node_p_acc == 2 / 8
    node_p_acc = node_probability_accepted(
        tree.root.children[0].children[0].children[0]
    )
    assert node_p_acc == 1 / 8
