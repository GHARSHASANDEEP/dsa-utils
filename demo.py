from dsa_utils import two_sum_pairs, max_subarray_sum_k, CustomHashMap

def demo_two_sum():
    s = input("Enter numbers (comma separated): ").strip()
    nums = [int(x) for x in s.split(",")]
    k = int(input("Enter target k: "))
    print("Pairs count:", two_sum_pairs(nums, k))

def demo_max_sum():
    s = input("Enter numbers (comma separated): ").strip()
    nums = [int(x) for x in s.split(",")]
    k = int(input("Enter window length k: "))
    print("Max sum:", max_subarray_sum_k(nums, k))

def demo_hashmap():
    print("Demo CustomHashMap")
    m = CustomHashMap()
    m.put("x", 10)
    m.put("y", 20)
    print("Keys:", m.keys())
    print("Get x:", m.get("x"))
    m.remove("x")
    print("Contains x after remove:", m.contains("x"))

if __name__ == "__main__":
    print("Choose demo: 1) two-sum  2) max-sum  3) hashmap")
    c = input("> ")
    if c == "1":
        demo_two_sum()
    elif c == "2":
        demo_max_sum()
    else:
        demo_hashmap()
