import pytest

from suffix_tree.suffix_tree import SuffixTree


@pytest.fixture
def simple_suffix_tree():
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
    yield tree
