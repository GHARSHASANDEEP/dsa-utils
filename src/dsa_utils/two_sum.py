def two_sum_pairs(nums, k):
    count = 0
    freq = {}
    for x in nums:
        comp = k - x
        if comp in freq:
            count += freq[comp]
        freq[x] = freq.get(x, 0) + 1
    return count
