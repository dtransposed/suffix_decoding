from .node import Node


def node_probability_observed(node: Node) -> float:
    """
    Calculates the probability of the node being observed,
    given the frequency of the node and the frequencies of the sibling nodes.
    """
    # The observed probability is only defined for non-root nodes, since it
    # depends on the distribution of the parent's children.
    assert not node.is_root(), "Observed probability is undefined for the root node"
    count = node.count
    sibling_nodes = node.parent.children
    node_probability = count / sum(child.count for child in sibling_nodes)
    assert 0 <= node_probability <= 1
    return node_probability


def node_probability_accepted(node: Node) -> float:
    """
    Calculates the probability of the node being accepted,
    given the probability of the node being observed and the probability of the parent node being accepted.
    The probability of the root node being accepted is 1.
    """
    if node.is_root():
        return 1
    parent_node = node.parent
    d_parent = node_probability_accepted(parent_node)
    d = d_parent * node_probability_observed(node)
    assert 0 <= d <= 1
    return d


