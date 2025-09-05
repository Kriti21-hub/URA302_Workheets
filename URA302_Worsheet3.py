import math
from typing import List, Dict, Tuple

# 1
def diff_from_17(n: int) -> int:
    """Return absolute difference from 17; if n > 17 return twice the absolute difference."""
    diff = abs(n - 17)
    return diff if n <= 17 else 2 * diff

# 2
def test_range(n: int) -> bool:
    """Return True if n is within 100..1000 (inclusive) or equals 2000."""
    return (100 <= n <= 1000) or (n == 2000)

# 3
def reverse_string(s: str) -> str:
    """Return reversed string."""
    return s[::-1]

# 4
def count_case(s: str) -> Dict[str, int]:
    """Count uppercase and lowercase characters and return as a dict."""
    upper = sum(1 for ch in s if ch.isupper())
    lower = sum(1 for ch in s if ch.islower())
    return {"uppercase": upper, "lowercase": lower}

# 5
def distinct_elements(lst: List) -> List:
    """Return a list of distinct elements preserving original order."""
    return list(dict.fromkeys(lst))

# 6
def even_numbers(lst: List[int]) -> List[int]:
    """Return even numbers from the given list."""
    return [x for x in lst if isinstance(x, int) and x % 2 == 0]

# 7
def robot_outer():
    """Outer function with an inner function move() called inside."""
    def move(direction: str = "up"):
        return f"Robot moves {direction}"

    # call inner function
    return move("forward")

# 8
def student(name, age, course):
    """Example function (doesn't need to return)."""
    return f"Student: {name}, {age}, {course}"

# helper: show function argument names using function attributes
def show_function_arg_names(func):
    argcount = func.__code__.co_argcount
    argnames = func.__code__.co_varnames[:argcount]
    return list(argnames)

# 9
def move_robot(x: int, y: int, direction: str) -> Tuple[int, int]:
    """Move robot by one unit in the given direction."""
    dirs = {
        "up": (0, 1),
        "down": (0, -1),
        "left": (-1, 0),
        "right": (1, 0),
    }
    dx, dy = dirs.get(direction, (0, 0))
    return x + dx, y + dy

# 10
def classify_temperature(temp: float) -> str:
    """Classify temperature as Cold, Moderate, or Hot."""
    if temp < 15:
        return "Cold"
    if 15 <= temp <= 30:
        return "Moderate"
    return "Hot"

# 11
def is_goal_reached(path: List[str]) -> bool:
    """Simulate moves from (0,0) and check if final position is (2,0)."""
    x, y = 0, 0
    for move in path:
        x, y = move_robot(x, y, move)
    return (x, y) == (2, 0)

# 12
class Student:
    def __init__(self, student_id: int, student_name: str, student_class: str = None):
        self.student_id = student_id
        self.student_name = student_name
        # add new attribute student_class (can be None)
        self.student_class = student_class

    def display_attributes(self):
        """Display all attributes and their values."""
        for k, v in self.__dict__.items():
            print(f"{k}: {v}")

# 13 - Using same Student class to create instances and print

# 14
class Circle:
    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        return math.pi * (self.radius ** 2)

    def perimeter(self) -> float:
        return 2 * math.pi * self.radius

# 15
class StringProcessor:
    def __init__(self):
        self.value = ""

    def get_String(self, s: str):
        self.value = s

    def print_String(self):
        print(self.value.upper())

# 16
class Robot:
    def __init__(self, name: str, task: str, battery_level: float = 100.0):
        self.name = name
        self.task = task
        self.battery_level = float(battery_level)

    def perform_task(self):
        print(f"{self.name} is performing: {self.task}")
        self.battery_level = max(0.0, self.battery_level - 10.0)
        print(f"Battery decreased to {self.battery_level}%")

    def recharge(self):
        self.battery_level = 100.0
        print(f"{self.name} recharged to {self.battery_level}%")

    def status(self):
        print(f"Name: {self.name}\nTask: {self.task}\nBattery: {self.battery_level}%")


# Simple demos / tests
if __name__ == "__main__":
    print("1.", diff_from_17(20))           # expect 6*2 = 6? actually abs(20-17)=3 -> twice -> 6
    print("1.", diff_from_17(10))           # expect 7

    print("2.", test_range(500), test_range(2000), test_range(50))

    print("3.", reverse_string("robot"))

    print("4.", count_case("HelloWorld123"))

    print("5.", distinct_elements([1, 2, 2, 3, 1, 4]))

    print("6.", even_numbers([1,2,3,4,5,6,7,8,9]))

    print("7.", robot_outer())

    # 8: show function argument names
    print("8.", show_function_arg_names(student))

    print("9.", move_robot(0, 0, "up"))

    print("10.", classify_temperature(10), classify_temperature(20), classify_temperature(35))

    print("11.", is_goal_reached(["up", "right", "right", "down"]))  # starting (0,0) goes to (2,0) -> True
    print("11.", is_goal_reached(["right", "right"]))

    print("12. Create and display Student attributes:")
    s = Student(101, "Alice", "10A")
    s.display_attributes()

    print("13. Instances student1 & student2:")
    student1 = Student(1, "John", "12B")
    student2 = Student(2, "Jane", "12B")
    print("student1:")
    student1.display_attributes()
    print("student2:")
    student2.display_attributes()

    print("14. Circle area & perimeter:")
    c = Circle(3)
    print(round(c.area(), 4), round(c.perimeter(), 4))

    print("15. StringProcessor demo:")
    sp = StringProcessor()
    sp.get_String("hello world")
    sp.print_String()

    print("16. Robot demo:")
    r = Robot("R2-D2", "patrol")
    r.status()
    r.perform_task()
    r.status()
    r.recharge()
    r.status()
