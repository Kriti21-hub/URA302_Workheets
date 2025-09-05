# URA302_Worksheet1.py
# Solutions for Worksheet 1: Introduction to Python
import math
from math import sqrt
from typing import Tuple

# 1. Print the specific formatted string
def q1_twinkle():
    text = ("Twinkle, twinkle, little star,\n"
            "    How I wonder what you are!\n"
            "        Up above the world so high,\n"
            "        Like a diamond in the sky.\n"
            "Twinkle, twinkle, little star,\n"
            "    How I wonder what you are!")
    return text

# 2. Accept first and last name and print in reverse order
def q2_reverse_name(first: str, last: str) -> str:
    return f"{last} {first}"

# 3. Area of a circle given radius
def q3_area_circle(radius: float) -> float:
    return math.pi * radius * radius

# 4. Display first and last colors from list
def q4_first_last(color_list):
    if not color_list:
        return None, None
    return color_list[0], color_list[-1]

# 5. Compute n + nn + nnn (where n is digit/string)
def q5_n_nn_nnn(n: str) -> int:
    # n is received as string to support n like '5'
    n1 = int(n)
    n2 = int(n * 2)   # 'nn'
    n3 = int(n * 3)   # 'nnn'
    return n1 + n2 + n3

# 6. Sequence of comma-separated numbers -> list and tuple
def q6_list_tuple_from_csv(s: str) -> Tuple[list, tuple]:
    items = [item.strip() for item in s.split(',') if item.strip() != ""]
    # try convert ints if possible
    parsed = []
    for it in items:
        try:
            parsed.append(int(it))
        except ValueError:
            try:
                parsed.append(float(it))
            except ValueError:
                parsed.append(it)
    return parsed, tuple(parsed)

# 7. Celsius to Fahrenheit
def q7_c_to_f(celsius: float) -> float:
    return (celsius * 9/5) + 32

# 8. Swap two numbers, then increment one variable (we'll increment the first variable after swap)
def q8_swap_and_increment(a: float, b: float) -> Tuple[float, float]:
    # swap using tuple unpacking
    a, b = b, a
    # increment first variable (a) by 1 (this satisfies "Add incrementally in any one variable")
    a = a + 1
    return a, b

# Also show swap using arithmetic (no temp) as alternative
def q8_swap_arithmetic(a: float, b: float) -> Tuple[float, float]:
    a = a + b
    b = a - b
    a = a - b
    # then increment a
    a = a + 1
    return a, b

# 9. Odd or even
def q9_odd_even(n: int) -> str:
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"

# 10. Leap year check
def q10_is_leap_year(year: int) -> bool:
    # Gregorian rules: divisible by 4, but if divisible by 100 it's not a leap year unless divisible by 400
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

# 11. Euclidean distance between two coordinates (x1,y1) and (x2,y2)
def q11_euclidean_distance(x1: float, y1: float, x2: float, y2: float) -> float:
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

# 12. Check if three angles can form a triangle
def q12_can_form_triangle(a1: float, a2: float, a3: float) -> bool:
    # all angles > 0 and sum == 180
    return (a1 > 0 and a2 > 0 and a3 > 0) and abs((a1 + a2 + a3) - 180) < 1e-9

# 13. Compound interest for given values
def q13_compound_interest(principal: float, rate_percent: float, times_per_year: int, years: float) -> float:
    # A = P * (1 + r/n)^(n*t), return interest (A - P) or return A depending on requirement
    r = rate_percent / 100.0
    amount = principal * ((1 + r/times_per_year) ** (times_per_year * years))
    return amount  # if you want interest only use amount - principal

# 14. Prime check
def q14_is_prime(n: int) -> bool:
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

# 15. Sum of squares: 1^2 + 2^2 + ... + N^2
def q15_sum_of_squares(N: int) -> int:
    # closed form: N*(N+1)*(2N+1)/6
    return N * (N + 1) * (2 * N + 1) // 6

# ----------------
# Example runs / demo usage
# ----------------
if __name__ == "__main__":
    print("Q1:\n", q1_twinkle())
    print("\nQ2:", q2_reverse_name("Kriti", "Verma"))
    print("\nQ3 area radius 5:", round(q3_area_circle(5), 4))
    colors = ["Red", "Green", "White", "Black"]
    print("\nQ4 first and last:", q4_first_last(colors))
    print("\nQ5 for n=5:", q5_n_nn_nnn("5"))
    csv = "3, 5, 7, 23"
    print("\nQ6 list and tuple:", q6_list_tuple_from_csv(csv))
    print("\nQ7 30C in F:", q7_c_to_f(30))
    print("\nQ8 swap & inc (2, 9):", q8_swap_and_increment(2, 9))
    print("\nQ9 7 is:", q9_odd_even(7))
    print("\nQ10 2024 leap?:", q10_is_leap_year(2024))
    print("\nQ11 distance (0,0) to (3,4):", q11_euclidean_distance(0,0,3,4))
    print("\nQ12 triangle (60,60,60):", q12_can_form_triangle(60,60,60))
    print("\nQ13 compound A for P=1000 r=5% n=12 t=2:", round(q13_compound_interest(1000, 5, 12, 2), 2))
    print("\nQ14 is 29 prime?:", q14_is_prime(29))
    print("\nQ15 sum squares N=5:", q15_sum_of_squares(5))
