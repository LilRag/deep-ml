from collections import Counter
def merge_once(tokens):
    if len(tokens) < 2:
        return list(tokens)

    # 1. Count adjacent pairs (non-overlapping, left to right) and record first appearance
    counts = {}
    i = 0
    while i < len(tokens) - 1:
        pair = (tokens[i], tokens[i + 1])
        counts[pair] = counts.get(pair, 0) + 1
        # If the next symbol also starts the same pair, don't double-count the overlap
        if i + 2 < len(tokens) and tokens[i] == tokens[i + 1] == tokens[i + 2]:
            i += 2
        else:
            i += 1

    # 2. Pick the most frequent pair (Python's max() keeps the first one on a tie)
    best_pair = max(counts, key=counts.get)
    a, b = best_pair
    merged_symbol = a + b

    # 3. Replace every occurrence, left to right
    result = []
    i = 0
    while i < len(tokens):
        if i < len(tokens) - 1 and tokens[i] == a and tokens[i + 1] == b:
            result.append(merged_symbol)
            i += 2
        else:
            result.append(tokens[i])
            i += 1

    return result