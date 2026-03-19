def missing_elements(my_list: list) -> list:
    return [x for x in range(my_list[0], my_list[-1]+1) if x not in my_list]

def count_occurrences(my_list: list) -> dict:
    counts = {}
    for x in my_list:
        counts[x] = counts.get(x, 0) + 1
    return counts

def common_elements(list1: list, list2: list) -> list:
    return list(set(list1) & set(list2))

def char_frequency(my_string: str) -> dict:
    freq = {}
    for c in my_string:
        freq[c] = freq.get(c, 0) + 1
    return freq

def unique_words(my_string: str) -> int:
    return len(set(my_string.split()))

def word_frequency(my_string: str) -> dict:
    freq = {}
    for word in my_string.split():
        freq[word] = freq.get(word, 0) + 1
    return freq

def count_in_range(my_list: list, start: int, end: int) -> int:
    return len({x for x in my_list if start <= x <= end})

def swap_dict(d: dict) -> dict:
    res = {}
    for k, v in d.items():
        if v not in res:
            res[v] = k
    return res

def is_subset(set1: set, set2: set) -> bool:
    return set2 <= set1

def list_intersection(list1: list, list2: list) -> list:
    return list(set(list1) & set(list2))

def list_union(list1: list, list2: list) -> list:
    return list(set(list1) | set(list2))

def most_frequent(my_list: list) -> int:
    counts = count_occurrences(my_list)
    return max(counts, key=counts.get)

def least_frequent(my_list: list) -> int:
    counts = count_occurrences(my_list)
    return min(counts, key=counts.get)