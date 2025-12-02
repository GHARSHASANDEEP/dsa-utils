from dsa_utils.hashmap import CustomHashMap
from dsa_utils.two_sum import two_sum_pairs
from dsa_utils.sliding_window import max_subarray_sum_k

def test_hashmap():
    m = CustomHashMap()
    m.put("a", 1)
    m.put("b", 2)
    assert m.get("a") == 1
    assert m.contains("b") is True
    m.remove("a")
    assert m.contains("a") is False

def test_two_sum():
    assert two_sum_pairs([1,2,3,4,5], 6) == 2
    assert two_sum_pairs([1,1,1,1], 2) == 6

def test_sliding_window():
    assert max_subarray_sum_k([1,2,3,4,5], 2) == 9
    assert max_subarray_sum_k([5,4,3,2,1], 3) == 12
