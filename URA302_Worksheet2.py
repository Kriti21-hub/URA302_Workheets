# URA302_Worksheet2.py
import random
import string
import math
from typing import List, Tuple, Dict, Set

# ---------- 1. List L operations ----------
def q1_list_operations():
    L = [11, 12, 13, 14]
    # (i) add 50 and 60 to L
    L.append(50)
    L.append(60)
    added = L.copy()

    # (ii) remove 11 and 13 from L (if present)
    if 11 in L: L.remove(11)
    if 13 in L: L.remove(13)
    removed = L.copy()

    # (iii) sort ascending
    asc = sorted(L)

    # (iv) sort descending
    desc = sorted(L, reverse=True)

    # (v) search for 13 in L (True/False)
    found_13 = 13 in L

    # (vi) count number of elements
    count = len(L)

    # (vii) sum all elements
    total_sum = sum(L)

    # (viii) sum all odd numbers
    sum_odd = sum(x for x in L if x % 2 != 0)

    # (ix) sum all even numbers
    sum_even = sum(x for x in L if x % 2 == 0)

    # (x) sum all prime numbers in L
    def is_prime(n: int) -> bool:
        if n <= 1: return False
        if n <= 3: return True
        if n % 2 == 0: return False
        r = int(math.sqrt(n))
        for i in range(3, r+1, 2):
            if n % i == 0:
                return False
        return True

    sum_primes = sum(x for x in L if is_prime(x))

    # (xi) clear all elements in L
    L_copy = L.copy()
    L_copy.clear()
    # (xii) delete L
    L_deleted_repr = "L deleted"  # we can't return deleted variable; demonstration only

    return {
        "initial_after_add": added,
        "after_remove": removed,
        "asc": asc,
        "desc": desc,
        "found_13": found_13,
        "count": count,
        "total_sum": total_sum,
        "sum_odd": sum_odd,
        "sum_even": sum_even,
        "sum_primes": sum_primes,
        "cleared_list": L_copy,
        "deleted": L_deleted_repr
    }

# ---------- 2. Sum all items in list without using built-in sum ----------
def q2_sum_list_no_builtin(lst: List[float]) -> float:
    total = 0
    for x in lst:
        total += x
    return total

# ---------- 3. Multiply all items in list without built-in ----------
def q3_product_list_no_builtin(lst: List[float]) -> float:
    if not lst:
        return 0
    prod = 1
    for x in lst:
        prod *= x
    return prod

# ---------- 4. Generate 3*4*6 3D array with '*' ----------
def q4_3d_star_array() -> List[List[List[str]]]:
    depth = 3
    rows = 4
    cols = 6
    return [[['*' for _ in range(cols)] for _ in range(rows)] for _ in range(depth)]

# ---------- 5. Dictionary D operations ----------
def q5_dict_operations():
    D = {1:5.6, 2:7.8, 3:6.6, 4:8.7, 5:7.7}
    # (i) add key=8 value=8.8
    D[8] = 8.8
    # (ii) remove key=2
    D.pop(2, None)
    # (iii) check whether key 6 present
    key6_present = 6 in D
    # (iv) count elements
    count = len(D)
    # (v) add all values present in D
    sum_values = sum(D.values())
    # (vi) update value of key 3 to 7.1
    if 3 in D:
        D[3] = 7.1
    # (vii) clear dictionary
    D_cleared = D.copy()
    D_cleared.clear()
    return {
        "after_add_and_remove": D,
        "key6_present": key6_present,
        "count": count,
        "sum_values": sum_values,
        "after_update_key3": D,
        "cleared_dict": D_cleared
    }

# ---------- 6. Set S1 and S2 operations ----------
def q6_set_operations():
    S1 = {10, 20, 30, 40, 50, 60}
    S2 = {40, 50, 60, 70, 80, 90}
    # (i) add 55 and 66 to S1
    S1.add(55)
    S1.add(66)
    # (ii) remove 10 and 30 from S1 (use discard to avoid errors if missing)
    S1.discard(10)
    S1.discard(30)
    # (iii) check whether 40 in S1
    has_40 = 40 in S1
    # (iv) union
    union_set = S1.union(S2)
    # (v) intersection
    intersection_set = S1.intersection(S2)
    # (vi) S1 - S2
    diff_set = S1.difference(S2)
    return {
        "S1_after_add_remove": S1,
        "has_40": has_40,
        "union": union_set,
        "intersection": intersection_set,
        "difference": diff_set
    }

# ---------- 7. Misc tasks ----------
# (i) 100 random strings length between 6 and 8, letters only
def q7_random_strings(n_strings: int = 100, min_len: int = 6, max_len: int = 8) -> List[str]:
    result = []
    alphabet = string.ascii_letters  # A-Z + a-z
    for _ in range(n_strings):
        length = random.randint(min_len, max_len)
        s = ''.join(random.choice(alphabet) for _ in range(length))
        result.append(s)
    return result

# (ii) print all prime numbers between 600 and 800
def q7_primes_between(a: int = 600, b: int = 800) -> List[int]:
    def is_prime(n: int) -> bool:
        if n <= 1: return False
        if n <= 3: return True
        if n % 2 == 0: return False
        r = int(math.sqrt(n))
        for i in range(3, r+1, 2):
            if n % i == 0:
                return False
        return True
    return [x for x in range(a, b+1) if is_prime(x)]

# (iii) numbers between 100 and 1000 divisible by 7 and 9
def q7_div_by_7_and_9(a: int = 100, b: int = 1000) -> List[int]:
    # divisible by both 7 and 9 -> divisible by lcm(7,9)=63
    return [x for x in range(a, b+1) if x % 63 == 0]

# ---------- 8. Display exam schedule ----------
def q8_exam_start_date(exam_st_date: Tuple[int, int, int]) -> str:
    d, m, y = exam_st_date
    return f"The examination will start from: {d} / {m} / {y}"

# ---------- 9. Print numbers divisible by 5 from a list ----------
def q9_divisible_by_5(nums: List[int]) -> List[int]:
    return [x for x in nums if x % 5 == 0]

# ---------- 10. Even or odd using boolean variables ----------
def q10_even_or_odd(n: int) -> Tuple[bool, str]:
    is_even = (n % 2 == 0)
    result = "Even" if is_even else "Odd"
    return is_even, result

# ---------- 11. Count occurrences of substring "Emma" ----------
def q11_count_emma(text: str) -> int:
    # case-sensitive as asked ("Emma")
    return text.count("Emma")

# ---------- 12. Create new list from two lists: odd from first, even from second ----------
def q12_create_new_list(list1: List[int], list2: List[int]) -> List[int]:
    return [x for x in list1 if x % 2 != 0] + [x for x in list2 if x % 2 == 0]

# ---------- 13. Robot positions: find positions where x-coordinate is even ----------
def q13_positions_x_even(positions: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
    return [pos for pos in positions if pos[0] % 2 == 0]

# ---------- 14. Sensor readings above 3.0 ----------
def q14_sensors_above_threshold(sensor_data: Dict[int, float], threshold: float = 3.0) -> List[int]:
    return [sensor_id for sensor_id, reading in sensor_data.items() if reading > threshold]

# ---------- 15. Commands not executed ----------
def q15_commands_not_executed(commands_received: Set[str], commands_executed: Set[str]) -> Set[str]:
    return commands_received.difference(commands_executed)

# ---------- Demo / Example usage ----------
if __name__ == "__main__":
    print("=== Q1 list operations ===")
    for k, v in q1_list_operations().items():
        print(f"{k}: {v}")

    print("\n=== Q2 sum without builtin ===")
    print(q2_sum_list_no_builtin([1,2,3,4,5]))

    print("\n=== Q3 product without builtin ===")
    print(q3_product_list_no_builtin([1,2,3,4]))

    print("\n=== Q4 3D star array dims ===")
    arr3d = q4_3d_star_array()
    print(len(arr3d), len(arr3d[0]), len(arr3d[0][0]))  # 3 4 6

    print("\n=== Q5 dict operations ===")
    for k, v in q5_dict_operations().items():
        print(f"{k}: {v}")

    print("\n=== Q6 set operations ===")
    for k, v in q6_set_operations().items():
        print(f"{k}: {v}")

    print("\n=== Q7 random strings (first 5) ===")
    rand_strs = q7_random_strings()
    print(rand_strs[:5])

    print("\n=== Q7 primes 600-800 (count) ===")
    primes_600_800 = q7_primes_between()
    print(len(primes_600_800), primes_600_800[:10])

    print("\n=== Q7 divisible by 7 and 9 between 100 and 1000 ===")
    print(q7_div_by_7_and_9())

    print("\n=== Q8 exam start date ===")
    print(q8_exam_start_date((11, 12, 2025)))

    print("\n=== Q9 divisible by 5 from sample ===")
    print(q9_divisible_by_5([12, 15, 20, 22, 25, 33]))

    print("\n=== Q10 even or odd ===")
    print(q10_even_or_odd(13))

    print("\n=== Q11 count 'Emma' ===")
    sample_text = "Emma is a good dancer. Emma likes music. emma is lowercase here."
    print(q11_count_emma(sample_text))  # counts only "Emma" exact matches

    print("\n=== Q12 create new list odd from first, even from second ===")
    print(q12_create_new_list([1,2,3,4,5], [10,11,12,13,14]))

    print("\n=== Q13 positions where x is even ===")
    print(q13_positions_x_even([(2,3),(4,5),(6,7),(7,8)]))

    print("\n=== Q14 sensors above 3.0 ===")
    print(q14_sensors_above_threshold({1:2.3, 2:4.5, 3:1.8, 4:3.6}))

    print("\n=== Q15 commands not executed ===")
    print(q15_commands_not_executed({"MOVE","TURN_LEFT","TURN_RIGHT","STOP"},{"MOVE","TURN_LEFT","STOP"}))

