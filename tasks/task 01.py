from typing import List
from collections import Counter


def topKfrequntele(nums: List[int], k: int) -> List[int]:
    freq = Counter(nums)
    pairs = list(freq.items())
    pairs.sort(key=lambda item: (-item[1], item[0]))
    output = []

    for i in range(k):
        output.append(pairs[i][0])

    return output


if __name__ == "__main__":
    values = input("Enter numbers: ").split()
    values = [int(x) for x in values]

    k_val = int(input("Enter k: "))

    answer = topKfrequntele(values, k_val)
    print("Top k frequent elements:", answer)
  
