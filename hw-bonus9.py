def two_sum(nums: list, target: int) -> tuple:
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return (seen[complement], i)
        seen[num] = i

def is_isomorphic(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    map_st, map_ts = {}, {}
    for cs, ct in zip(s, t):
        if map_st.get(cs, ct) != ct or map_ts.get(ct, cs) != cs:
            return False
        map_st[cs] = ct
        map_ts[ct] = cs
    return True

def is_alien_sorted(words: list, order: str) -> bool:
    order_index = {c: i for i, c in enumerate(order)}
    for i in range(len(words)-1):
        w1, w2 = words[i], words[i+1]
        for j in range(min(len(w1), len(w2))):
            if w1[j] != w2[j]:
                if order_index[w1[j]] > order_index[w2[j]]:
                    return False
                break
        else:
            if len(w1) > len(w2):
                return False
    return True

def length_of_longest_substring(s: str) -> int:
    seen = {}
    start = max_len = 0
    for i, c in enumerate(s):
        if c in seen and seen[c] >= start:
            start = seen[c] + 1
        seen[c] = i
        max_len = max(max_len, i - start + 1)
    return max_len

def group_shifted(strings: list) -> list:
    from collections import defaultdict
    groups = defaultdict(list)
    for word in strings:
        key = tuple((ord(word[i]) - ord(word[i-1])) % 26 for i in range(1, len(word)))
        groups[key].append(word)
    return list(groups.values())