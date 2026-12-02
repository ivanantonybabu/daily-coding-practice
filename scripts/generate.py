
from datetime import date
from pathlib import Path

EXERCISES = [
    {
        "title": "Reverse a String",
        "topic": "String Manipulation",
        "difficulty": "Easy",
        "problem": "Write a function that reverses a given string.",
        "solution": '''def reverse_string(text):
    return text[::-1]

print(reverse_string("python"))''',
        "explanation": "Python slicing with a step of -1 returns the string in reverse order."
    },
    {
        "title": "Find the Largest Number",
        "topic": "Arrays",
        "difficulty": "Easy",
        "problem": "Find the largest element in a list without using max().",
        "solution": '''def find_largest(numbers):
    largest = numbers[0]

    for num in numbers:
        if num > largest:
            largest = num

    return largest

print(find_largest([12, 45, 7, 89, 23]))''',
        "explanation": "Traverse the list while maintaining the largest value encountered."
    },
    {
        "title": "Check for Palindrome",
        "topic": "Strings",
        "difficulty": "Easy",
        "problem": "Check whether a string reads the same forward and backward.",
        "solution": '''def is_palindrome(text):
    return text == text[::-1]

print(is_palindrome("madam"))''',
        "explanation": "Compare the original string with its reversed version."
    },
    {
        "title": "Count Character Frequency",
        "topic": "Hash Maps",
        "difficulty": "Easy",
        "problem": "Count how many times each character occurs in a string.",
        "solution": '''def frequency(text):
    counts = {}

    for char in text:
        counts[char] = counts.get(char, 0) + 1

    return counts

print(frequency("programming"))''',
        "explanation": "A dictionary stores each character and increments its frequency."
    },
    {
        "title": "Two Sum",
        "topic": "Hash Maps",
        "difficulty": "Medium",
        "problem": "Find the indices of two numbers whose sum equals a target.",
        "solution": '''def two_sum(nums, target):
    seen = {}

    for i, num in enumerate(nums):
        needed = target - num

        if needed in seen:
            return [seen[needed], i]

        seen[num] = i

    return []

print(two_sum([2, 7, 11, 15], 9))''',
        "explanation": "A dictionary stores previously seen values, allowing an efficient lookup of the required complement."
    },
    {
        "title": "Fibonacci Sequence",
        "topic": "Dynamic Programming",
        "difficulty": "Easy",
        "problem": "Generate the first n Fibonacci numbers.",
        "solution": '''def fibonacci(n):
    result = []
    a, b = 0, 1

    for _ in range(n):
        result.append(a)
        a, b = b, a + b

    return result

print(fibonacci(10))''',
        "explanation": "Each Fibonacci number is the sum of the two preceding numbers."
    },
    {
        "title": "Check Prime Number",
        "topic": "Mathematics",
        "difficulty": "Easy",
        "problem": "Determine whether an integer is a prime number.",
        "solution": '''def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True

print(is_prime(29))''',
        "explanation": "A number only needs to be tested for divisors up to its square root."
    },
    {
        "title": "Remove Duplicates",
        "topic": "Arrays and Sets",
        "difficulty": "Easy",
        "problem": "Remove duplicate elements while preserving their order.",
        "solution": '''def remove_duplicates(items):
    result = []

    for item in items:
        if item not in result:
            result.append(item)

    return result

print(remove_duplicates([1, 2, 2, 3, 1, 4]))''',
        "explanation": "Build a new list and append an element only when it has not appeared before."
    }
]


def generate():
    today = date.today()
    filename = Path("daily") / f"{today.isoformat()}.md"

    if filename.exists():
        print("Today's exercise already exists.")
        return

    index = today.toordinal() % len(EXERCISES)
    exercise = EXERCISES[index]

    content = f"""# {exercise['title']}

**Date:** {today.isoformat()}

**Topic:** {exercise['topic']}

**Difficulty:** {exercise['difficulty']}

## Problem

{exercise['problem']}

## Reference Solution

```python
{exercise['solution']}
```

## Explanation

{exercise['explanation']}

---
Generated automatically by Daily Coding Practice.
"""

    filename.parent.mkdir(parents=True, exist_ok=True)
    filename.write_text(content, encoding="utf-8")

    print(f"Created: {filename}")


if __name__ == "__main__":
    generate()
