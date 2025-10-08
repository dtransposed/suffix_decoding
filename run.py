from suffix_tree import SuffixTree


def create_sequences(data: str) -> list[list[int]]:
    with open(data) as f:
        text = f.read()
    text = text.lower()
    paragraphs = text.split("\n\n")
    paragraphs = [
        paragraph.replace("\n", " ").replace(".", "") for paragraph in paragraphs
    ]
    sequences = [paragraph.split(" ") for paragraph in paragraphs]
    return sequences[:-1]


def main():
    idx = 1105
    max_pattern_size = 6
    sequences = create_sequences(data="./data/karamazov.txt")
    random_sequence = sequences[idx]
    tree = SuffixTree.from_sequences(sequences[:idx] + sequences[idx + 1 :])
    print(f"Created tree with {tree.num_nodes} nodes and depth {tree.max_depth}")
    candidate = tree.generate_candidate(
        random_sequence, max_pattern_size=max_pattern_size
    )
    print(
        f"Found candidate tree {candidate} with {candidate.num_nodes} nodes and depth {candidate.max_depth}"
    )
    print(
        f"Sequence: {' '.join(random_sequence)}\nwas completed using tree:\n{' '.join(candidate.most_likely_sequence())}"
    )


if __name__ == "__main__":
    main()
