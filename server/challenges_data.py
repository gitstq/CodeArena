"""Built-in challenge data for CodeArena.

Contains 55 programming challenges across 8 categories with full
starter code for Python, JavaScript, Go, and Rust, plus test cases,
hints, and Python solutions.
"""

from typing import Any, Dict, List


def _py(code: str) -> str:
    """Return Python code as-is (helper for readability)."""
    return code


def _js(code: str) -> str:
    """Return JavaScript code as-is (helper for readability)."""
    return code


def _go(code: str) -> str:
    """Return Go code as-is (helper for readability)."""
    return code


def _rs(code: str) -> str:
    """Return Rust code as-is (helper for readability)."""
    return code


BUILT_IN_CHALLENGES: List[Dict[str, Any]] = [
    # ===================================================================
    # WARM UP (10 challenges)
    # ===================================================================
    {
        "title": "Hello World",
        "difficulty": "easy",
        "category": "Warm Up",
        "description": (
            "Write a function that returns the string 'Hello, World!'.\n\n"
            "This is the classic first programming challenge. Simply return the greeting."
        ),
        "starter_code": {
            "python": _py("def hello_world() -> str:\n    # Your code here\n    pass"),
            "javascript": _js("function helloWorld() {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc helloWorld() string {\n    // Your code here\n    return \"\"\n}"),
            "rust": _rs("pub fn hello_world() -> String {\n    // Your code here\n    String::new()\n}"),
        },
        "test_cases": [
            {"input": "", "expected": "Hello, World!"},
        ],
        "hints": [
            "Just return the string literal 'Hello, World!'",
            "In Python: return 'Hello, World!'",
            "Make sure there is an exclamation mark at the end.",
        ],
        "solution": {
            "python": _py("def hello_world() -> str:\n    return 'Hello, World!'"),
        },
    },
    {
        "title": "Two Sum",
        "difficulty": "easy",
        "category": "Warm Up",
        "description": (
            "Given a list of integers `nums` and an integer `target`, return the **indices** of the two numbers "
            "such that they add up to `target`.\n\n"
            "You may assume that each input would have **exactly one solution**, and you may not use the same "
            "element twice.\n\n"
            "Return the indices as a list of two integers.\n\n"
            "**Example:**\n```\nInput: nums = [2, 7, 11, 15], target = 9\nOutput: [0, 1]\nExplanation: nums[0] + nums[1] = 2 + 7 = 9\n```"
        ),
        "starter_code": {
            "python": _py("def two_sum(nums: list, target: int) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function twoSum(nums, target) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc twoSum(nums []int, target int) []int {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn two_sum(nums: Vec<i32>, target: i32) -> Vec<usize> {\n    // Your code here\n    vec![]\n}"),
        },
        "test_cases": [
            {"input": "[2, 7, 11, 15], 9", "expected": "[0, 1]"},
            {"input": "[3, 2, 4], 6", "expected": "[1, 2]"},
            {"input": "[3, 3], 6", "expected": "[0, 1]"},
        ],
        "hints": [
            "Think about using a hash map to store numbers you've seen and their indices.",
            "For each number, check if (target - current_number) is already in the hash map.",
            "The hash map approach gives O(n) time complexity.",
        ],
        "solution": {
            "python": _py(
                "def two_sum(nums: list, target: int) -> list:\n"
                "    seen = {}\n"
                "    for i, num in enumerate(nums):\n"
                "        complement = target - num\n"
                "        if complement in seen:\n"
                "            return [seen[complement], i]\n"
                "        seen[num] = i\n"
                "    return []"
            ),
        },
    },
    {
        "title": "Palindrome Check",
        "difficulty": "easy",
        "category": "Warm Up",
        "description": (
            "Given a string `s`, determine if it is a palindrome. A palindrome reads the same forward and backward.\n\n"
            "Only consider alphanumeric characters and ignore case.\n\n"
            "**Example:**\n```\nInput: 'A man, a plan, a canal: Panama'\nOutput: True\n\nInput: 'race a car'\nOutput: False\n```"
        ),
        "starter_code": {
            "python": _py("def is_palindrome(s: str) -> bool:\n    # Your code here\n    pass"),
            "javascript": _js("function isPalindrome(s) {\n    // Your code here\n}"),
            "go": _go("package main\n\nimport \"strings\"\n\nfunc isPalindrome(s string) bool {\n    // Your code here\n    return false\n}"),
            "rust": _rs("pub fn is_palindrome(s: &str) -> bool {\n    // Your code here\n    false\n}"),
        },
        "test_cases": [
            {"input": "A man, a plan, a canal: Panama", "expected": "True"},
            {"input": "race a car", "expected": "False"},
            {"input": "hello", "expected": "False"},
            {"input": "madam", "expected": "True"},
        ],
        "hints": [
            "First clean the string: remove non-alphanumeric characters and convert to lowercase.",
            "Compare the cleaned string with its reverse.",
            "You can use two pointers starting from both ends moving toward the center.",
        ],
        "solution": {
            "python": _py(
                "def is_palindrome(s: str) -> bool:\n"
                "    cleaned = ''.join(c.lower() for c in s if c.isalnum())\n"
                "    return cleaned == cleaned[::-1]"
            ),
        },
    },
    {
        "title": "FizzBuzz",
        "difficulty": "easy",
        "category": "Warm Up",
        "description": (
            "Write a function that takes an integer `n` and returns a list of strings from 1 to n where:\n"
            "- For multiples of 3, use 'Fizz' instead of the number\n"
            "- For multiples of 5, use 'Buzz' instead of the number\n"
            "- For multiples of both 3 and 5, use 'FizzBuzz'\n"
            "- Otherwise, use the number as a string\n\n"
            "**Example:**\n```\nInput: 5\nOutput: ['1', '2', 'Fizz', '4', 'Buzz']\n```"
        ),
        "starter_code": {
            "python": _py("def fizzbuzz(n: int) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function fizzBuzz(n) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc fizzBuzz(n int) []string {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn fizzbuzz(n: i32) -> Vec<String> {\n    // Your code here\n    vec![]\n}"),
        },
        "test_cases": [
            {"input": "5", "expected": "['1', '2', 'Fizz', '4', 'Buzz']"},
            {"input": "15", "expected": "['1', '2', 'Fizz', '4', 'Buzz', 'Fizz', '7', '8', 'Fizz', 'Buzz', '11', 'Fizz', '13', '14', 'FizzBuzz']"},
            {"input": "1", "expected": "['1']"},
        ],
        "hints": [
            "Use the modulo operator (%) to check divisibility.",
            "Check for divisibility by 15 (both 3 and 5) FIRST, before checking 3 or 5 individually.",
            "Build the result list using a loop from 1 to n inclusive.",
        ],
        "solution": {
            "python": _py(
                "def fizzbuzz(n: int) -> list:\n"
                "    result = []\n"
                "    for i in range(1, n + 1):\n"
                "        if i % 15 == 0:\n"
                "            result.append('FizzBuzz')\n"
                "        elif i % 3 == 0:\n"
                "            result.append('Fizz')\n"
                "        elif i % 5 == 0:\n"
                "            result.append('Buzz')\n"
                "        else:\n"
                "            result.append(str(i))\n"
                "    return result"
            ),
        },
    },
    {
        "title": "Reverse String",
        "difficulty": "easy",
        "category": "Warm Up",
        "description": (
            "Given a string `s`, reverse it and return the result.\n\n"
            "**Example:**\n```\nInput: 'hello'\nOutput: 'olleh'\n\nInput: 'Python'\nOutput: 'nohtyP'\n```"
        ),
        "starter_code": {
            "python": _py("def reverse_string(s: str) -> str:\n    # Your code here\n    pass"),
            "javascript": _js("function reverseString(s) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc reverseString(s string) string {\n    // Your code here\n    return \"\"\n}"),
            "rust": _rs("pub fn reverse_string(s: &str) -> String {\n    // Your code here\n    String::new()\n}"),
        },
        "test_cases": [
            {"input": "hello", "expected": "olleh"},
            {"input": "Python", "expected": "nohtyP"},
            {"input": "a", "expected": "a"},
            {"input": "", "expected": ""},
        ],
        "hints": [
            "In Python, you can use slicing: s[::-1]",
            "You can also convert to a list, reverse it, and join back.",
            "For an in-place approach, use two pointers swapping characters from both ends.",
        ],
        "solution": {
            "python": _py("def reverse_string(s: str) -> str:\n    return s[::-1]"),
        },
    },
    {
        "title": "Max and Min",
        "difficulty": "easy",
        "category": "Warm Up",
        "description": (
            "Given a list of integers, return a list containing the maximum and minimum values: [max, min].\n\n"
            "**Example:**\n```\nInput: [3, 1, 4, 1, 5, 9, 2, 6]\nOutput: [9, 1]\n```"
        ),
        "starter_code": {
            "python": _py("def max_min(nums: list) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function maxMin(nums) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc maxMin(nums []int) []int {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn max_min(nums: Vec<i32>) -> Vec<i32> {\n    // Your code here\n    vec![]\n}"),
        },
        "test_cases": [
            {"input": "[3, 1, 4, 1, 5, 9, 2, 6]", "expected": "[9, 1]"},
            {"input": "[-1, -5, 0, 3]", "expected": "[3, -5]"},
            {"input": "[42]", "expected": "[42, 42]"},
        ],
        "hints": [
            "You can use built-in max() and min() functions.",
            "For a single pass, initialize max and min with the first element, then iterate.",
            "A single-pass approach is O(n) while using both max() and min() is also O(n) but iterates twice.",
        ],
        "solution": {
            "python": _py("def max_min(nums: list) -> list:\n    return [max(nums), min(nums)]"),
        },
    },
    {
        "title": "Even or Odd",
        "difficulty": "easy",
        "category": "Warm Up",
        "description": (
            "Given an integer `n`, return 'Even' if it is even, 'Odd' if it is odd.\n\n"
            "**Example:**\n```\nInput: 4\nOutput: 'Even'\n\nInput: 7\nOutput: 'Odd'\n```"
        ),
        "starter_code": {
            "python": _py("def even_or_odd(n: int) -> str:\n    # Your code here\n    pass"),
            "javascript": _js("function evenOrOdd(n) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc evenOrOdd(n int) string {\n    // Your code here\n    return \"\"\n}"),
            "rust": _rs("pub fn even_or_odd(n: i32) -> String {\n    // Your code here\n    String::new()\n}"),
        },
        "test_cases": [
            {"input": "4", "expected": "Even"},
            {"input": "7", "expected": "Odd"},
            {"input": "0", "expected": "Even"},
            {"input": "-3", "expected": "Odd"},
        ],
        "hints": [
            "Use the modulo operator: n % 2.",
            "If n % 2 == 0, the number is even.",
            "Negative numbers follow the same rule.",
        ],
        "solution": {
            "python": _py("def even_or_odd(n: int) -> str:\n    return 'Even' if n % 2 == 0 else 'Odd'"),
        },
    },
    {
        "title": "Factorial",
        "difficulty": "easy",
        "category": "Warm Up",
        "description": (
            "Given a non-negative integer `n`, return its factorial.\n\n"
            "The factorial of n (n!) is the product of all positive integers less than or equal to n. "
            "By definition, 0! = 1.\n\n"
            "**Example:**\n```\nInput: 5\nOutput: 120\nExplanation: 5! = 5 * 4 * 3 * 2 * 1 = 120\n```"
        ),
        "starter_code": {
            "python": _py("def factorial(n: int) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function factorial(n) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc factorial(n int) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn factorial(n: u64) -> u64 {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "5", "expected": "120"},
            {"input": "0", "expected": "1"},
            {"input": "1", "expected": "1"},
            {"input": "10", "expected": "3628800"},
        ],
        "hints": [
            "Use a loop from 1 to n, multiplying a running product.",
            "Alternatively, use recursion: n! = n * (n-1)!",
            "Don't forget the base case: 0! = 1.",
        ],
        "solution": {
            "python": _py(
                "def factorial(n: int) -> int:\n"
                "    result = 1\n"
                "    for i in range(2, n + 1):\n"
                "        result *= i\n"
                "    return result"
            ),
        },
    },
    {
        "title": "Fibonacci Number",
        "difficulty": "easy",
        "category": "Warm Up",
        "description": (
            "Given an integer `n`, return the n-th Fibonacci number.\n\n"
            "The Fibonacci sequence: F(0) = 0, F(1) = 1, F(n) = F(n-1) + F(n-2).\n\n"
            "**Example:**\n```\nInput: 6\nOutput: 8\nExplanation: 0, 1, 1, 2, 3, 5, 8\n```"
        ),
        "starter_code": {
            "python": _py("def fibonacci(n: int) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function fibonacci(n) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc fibonacci(n int) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn fibonacci(n: u32) -> u64 {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "0", "expected": "0"},
            {"input": "1", "expected": "1"},
            {"input": "6", "expected": "8"},
            {"input": "10", "expected": "55"},
        ],
        "hints": [
            "Use iteration: keep track of the last two numbers and build up.",
            "Initialize a=0, b=1, then for each step: a, b = b, a+b.",
            "Avoid naive recursion for large n as it has O(2^n) time complexity.",
        ],
        "solution": {
            "python": _py(
                "def fibonacci(n: int) -> int:\n"
                "    if n <= 1:\n"
                "        return n\n"
                "    a, b = 0, 1\n"
                "    for _ in range(2, n + 1):\n"
                "        a, b = b, a + b\n"
                "    return b"
            ),
        },
    },
    {
        "title": "Greatest Common Divisor",
        "difficulty": "easy",
        "category": "Warm Up",
        "description": (
            "Given two integers `a` and `b`, return their greatest common divisor (GCD).\n\n"
            "**Example:**\n```\nInput: 48, 18\nOutput: 6\n\nInput: 7, 13\nOutput: 1\n```"
        ),
        "starter_code": {
            "python": _py("def gcd(a: int, b: int) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function gcd(a, b) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc gcd(a, b int) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn gcd(a: i64, b: i64) -> i64 {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "48, 18", "expected": "6"},
            {"input": "7, 13", "expected": "1"},
            {"input": "100, 25", "expected": "25"},
            {"input": "0, 5", "expected": "5"},
        ],
        "hints": [
            "Use the Euclidean algorithm: gcd(a, b) = gcd(b, a % b).",
            "Keep applying the formula until b becomes 0, then return a.",
            "Make sure to handle the case where one of the numbers is 0.",
        ],
        "solution": {
            "python": _py(
                "def gcd(a: int, b: int) -> int:\n"
                "    a, b = abs(a), abs(b)\n"
                "    while b:\n"
                "        a, b = b, a % b\n"
                "    return a"
            ),
        },
    },
    # ===================================================================
    # ARRAYS & STRINGS (10 challenges)
    # ===================================================================
    {
        "title": "Remove Duplicates from Sorted Array",
        "difficulty": "easy",
        "category": "Arrays & Strings",
        "description": (
            "Given a sorted list of integers `nums`, remove the duplicates in-place and return the number "
            "of unique elements.\n\n"
            "Do not allocate extra space for another list; you must do this by modifying the input list in-place.\n\n"
            "**Example:**\n```\nInput: [1, 1, 2]\nOutput: 2\nExplanation: The first 2 elements should be [1, 2]\n```"
        ),
        "starter_code": {
            "python": _py("def remove_duplicates(nums: list) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function removeDuplicates(nums) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc removeDuplicates(nums []int) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn remove_duplicates(nums: &mut Vec<i32>) -> usize {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "[1, 1, 2]", "expected": "2"},
            {"input": "[0, 0, 1, 1, 1, 2, 2, 3, 3, 4]", "expected": "5"},
            {"input": "[1]", "expected": "1"},
        ],
        "hints": [
            "Use two pointers: one to track the position for unique elements, one to iterate.",
            "When you find a new unique element, place it at the write pointer and increment.",
            "Since the array is sorted, duplicates are always adjacent.",
        ],
        "solution": {
            "python": _py(
                "def remove_duplicates(nums: list) -> int:\n"
                "    if not nums:\n"
                "        return 0\n"
                "    write = 1\n"
                "    for read in range(1, len(nums)):\n"
                "        if nums[read] != nums[read - 1]:\n"
                "            nums[write] = nums[read]\n"
                "            write += 1\n"
                "    return write"
            ),
        },
    },
    {
        "title": "Rotate Array",
        "difficulty": "medium",
        "category": "Arrays & Strings",
        "description": (
            "Given a list `nums` and an integer `k`, rotate the list to the right by `k` steps.\n\n"
            "**Example:**\n```\nInput: nums = [1, 2, 3, 4, 5, 6, 7], k = 3\nOutput: [5, 6, 7, 1, 2, 3, 4]\n```"
        ),
        "starter_code": {
            "python": _py("def rotate(nums: list, k: int) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function rotate(nums, k) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc rotate(nums []int, k int) []int {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn rotate(nums: &mut Vec<i32>, k: i32) {\n    // Your code here\n}"),
        },
        "test_cases": [
            {"input": "[1, 2, 3, 4, 5, 6, 7], 3", "expected": "[5, 6, 7, 1, 2, 3, 4]"},
            {"input": "[1, 2], 3", "expected": "[2, 1]"},
            {"input": "[1], 0", "expected": "[1]"},
        ],
        "hints": [
            "First reduce k: k = k % len(nums) to handle cases where k > len(nums).",
            "You can use the reversal method: reverse the entire array, then reverse the first k elements, then reverse the rest.",
            "Or use slicing: nums[-k:] + nums[:-k].",
        ],
        "solution": {
            "python": _py(
                "def rotate(nums: list, k: int) -> list:\n"
                "    if not nums:\n"
                "        return nums\n"
                "    k = k % len(nums)\n"
                "    return nums[-k:] + nums[:-k]"
            ),
        },
    },
    {
        "title": "Longest Substring Without Repeating Characters",
        "difficulty": "medium",
        "category": "Arrays & Strings",
        "description": (
            "Given a string `s`, find the length of the longest substring without repeating characters.\n\n"
            "**Example:**\n```\nInput: 'abcabcbb'\nOutput: 3\nExplanation: 'abc' is the longest substring without repeating characters.\n\nInput: 'bbbbb'\nOutput: 1\n```"
        ),
        "starter_code": {
            "python": _py("def length_of_longest_substring(s: str) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function lengthOfLongestSubstring(s) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc lengthOfLongestSubstring(s string) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn length_of_longest_substring(s: &str) -> usize {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "abcabcbb", "expected": "3"},
            {"input": "bbbbb", "expected": "1"},
            {"input": "pwwkew", "expected": "3"},
            {"input": "", "expected": "0"},
        ],
        "hints": [
            "Use a sliding window approach with two pointers.",
            "Use a hash set to track characters in the current window.",
            "When a duplicate is found, move the left pointer past the previous occurrence.",
        ],
        "solution": {
            "python": _py(
                "def length_of_longest_substring(s: str) -> int:\n"
                "    char_set = set()\n"
                "    left = 0\n"
                "    max_len = 0\n"
                "    for right in range(len(s)):\n"
                "        while s[right] in char_set:\n"
                "            char_set.remove(s[left])\n"
                "            left += 1\n"
                "        char_set.add(s[right])\n"
                "        max_len = max(max_len, right - left + 1)\n"
                "    return max_len"
            ),
        },
    },
    {
        "title": "Valid Parentheses",
        "difficulty": "easy",
        "category": "Arrays & Strings",
        "description": (
            "Given a string `s` containing just the characters '(', ')', '{', '}', '[' and ']', determine if the "
            "input string is valid.\n\n"
            "An input string is valid if:\n"
            "1. Open brackets must be closed by the same type of brackets.\n"
            "2. Open brackets must be closed in the correct order.\n"
            "3. Every close bracket has a corresponding open bracket of the same type.\n\n"
            "**Example:**\n```\nInput: '()'\nOutput: True\n\nInput: '()[]{}'\nOutput: True\n\nInput: '(]'\nOutput: False\n```"
        ),
        "starter_code": {
            "python": _py("def is_valid(s: str) -> bool:\n    # Your code here\n    pass"),
            "javascript": _js("function isValid(s) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc isValid(s string) bool {\n    // Your code here\n    return false\n}"),
            "rust": _rs("pub fn is_valid(s: &str) -> bool {\n    // Your code here\n    false\n}"),
        },
        "test_cases": [
            {"input": "()", "expected": "True"},
            {"input": "()[]{}", "expected": "True"},
            {"input": "(]", "expected": "False"},
            {"input": "([)]", "expected": "False"},
            {"input": "{[]}", "expected": "True"},
        ],
        "hints": [
            "Use a stack data structure.",
            "Push opening brackets onto the stack. When you see a closing bracket, check if it matches the top of the stack.",
            "Use a mapping: ')' -> '(', ']' -> '[', '}' -> '{'.",
        ],
        "solution": {
            "python": _py(
                "def is_valid(s: str) -> bool:\n"
                "    stack = []\n"
                "    mapping = {')': '(', ']': '[', '}': '{'}\n"
                "    for char in s:\n"
                "        if char in mapping:\n"
                "            top = stack.pop() if stack else '#'\n"
                "            if mapping[char] != top:\n"
                "                return False\n"
                "        else:\n"
                "            stack.append(char)\n"
                "    return not stack"
            ),
        },
    },
    {
        "title": "Merge Sorted Arrays",
        "difficulty": "easy",
        "category": "Arrays & Strings",
        "description": (
            "Given two sorted lists `nums1` and `nums2`, merge them into one sorted list.\n\n"
            "**Example:**\n```\nInput: [1, 3, 5], [2, 4, 6]\nOutput: [1, 2, 3, 4, 5, 6]\n```"
        ),
        "starter_code": {
            "python": _py("def merge_sorted(nums1: list, nums2: list) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function mergeSorted(nums1, nums2) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc mergeSorted(nums1, nums2 []int) []int {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn merge_sorted(nums1: Vec<i32>, nums2: Vec<i32>) -> Vec<i32> {\n    // Your code here\n    vec![]\n}"),
        },
        "test_cases": [
            {"input": "[1, 3, 5], [2, 4, 6]", "expected": "[1, 2, 3, 4, 5, 6]"},
            {"input": "[], [1]", "expected": "[1]"},
            {"input": "[1, 2, 3], []", "expected": "[1, 2, 3]"},
            {"input": "[1, 1, 2], [1, 3]", "expected": "[1, 1, 1, 2, 3]"},
        ],
        "hints": [
            "Use two pointers, one for each array.",
            "Compare elements at both pointers and add the smaller one to the result.",
            "After one array is exhausted, append the remaining elements from the other.",
        ],
        "solution": {
            "python": _py(
                "def merge_sorted(nums1: list, nums2: list) -> list:\n"
                "    result = []\n"
                "    i = j = 0\n"
                "    while i < len(nums1) and j < len(nums2):\n"
                "        if nums1[i] <= nums2[j]:\n"
                "            result.append(nums1[i])\n"
                "            i += 1\n"
                "        else:\n"
                "            result.append(nums2[j])\n"
                "            j += 1\n"
                "    result.extend(nums1[i:])\n"
                "    result.extend(nums2[j:])\n"
                "    return result"
            ),
        },
    },
    {
        "title": "Group Anagrams",
        "difficulty": "medium",
        "category": "Arrays & Strings",
        "description": (
            "Given a list of strings `strs`, group the anagrams together.\n\n"
            "Return a list of groups where each group contains strings that are anagrams of each other.\n\n"
            "**Example:**\n```\nInput: ['eat', 'tea', 'tan', 'ate', 'nat', 'bat']\nOutput: [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]\n```"
        ),
        "starter_code": {
            "python": _py("def group_anagrams(strs: list) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function groupAnagrams(strs) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc groupAnagrams(strs []string) [][]string {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn group_anagrams(strs: Vec<&str>) -> Vec<Vec<String>> {\n    // Your code here\n    vec![]\n}"),
        },
        "test_cases": [
            {"input": "['eat', 'tea', 'tan', 'ate', 'nat', 'bat']", "expected": "[['bat'], ['nat', 'tan'], ['ate', 'eat', 'tea']]"},
            {"input": "['']", "expected": "[['']]"},
            {"input": "['a']", "expected": "[['a']]"},
        ],
        "hints": [
            "Anagrams have the same characters when sorted.",
            "Use a dictionary with sorted string as the key.",
            "Group all strings that produce the same sorted key together.",
        ],
        "solution": {
            "python": _py(
                "def group_anagrams(strs: list) -> list:\n"
                "    groups = {}\n"
                "    for s in strs:\n"
                "        key = ''.join(sorted(s))\n"
                "        if key not in groups:\n"
                "            groups[key] = []\n"
                "        groups[key].append(s)\n"
                "    return sorted([sorted(g) for g in groups.values()])"
            ),
        },
    },
    {
        "title": "String Compression",
        "difficulty": "medium",
        "category": "Arrays & Strings",
        "description": (
            "Given a list of characters `chars`, compress it in-place using the following algorithm:\n\n"
            "Begin with an empty string `s`. For each group of consecutive repeating characters:\n"
            "- If the group's length is 1, append the character to `s`.\n"
            "- Otherwise, append the character followed by the group length.\n\n"
            "Return the new length of the compressed array.\n\n"
            "**Example:**\n```\nInput: ['a', 'a', 'b', 'b', 'c', 'c', 'c']\nOutput: 6\nExplanation: The compressed array is ['a', '2', 'b', '2', 'c', '3']\n```"
        ),
        "starter_code": {
            "python": _py("def compress(chars: list) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function compress(chars) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc compress(chars []byte) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn compress(chars: &mut Vec<char>) -> usize {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "['a', 'a', 'b', 'b', 'c', 'c', 'c']", "expected": "6"},
            {"input": "['a']", "expected": "1"},
            {"input": "['a', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b', 'b']", "expected": "4"},
        ],
        "hints": [
            "Use two pointers: read pointer and write pointer.",
            "Count consecutive occurrences of the same character.",
            "Write the character and count (if > 1) to the write position.",
        ],
        "solution": {
            "python": _py(
                "def compress(chars: list) -> int:\n"
                "    write = 0\n"
                "    i = 0\n"
                "    while i < len(chars):\n"
                "        char = chars[i]\n"
                "        count = 0\n"
                "        while i < len(chars) and chars[i] == char:\n"
                "            i += 1\n"
                "            count += 1\n"
                "        chars[write] = char\n"
                "        write += 1\n"
                "        if count > 1:\n"
                "            for c in str(count):\n"
                "                chars[write] = c\n"
                "                write += 1\n"
                "    return write"
            ),
        },
    },
    {
        "title": "Find First and Last Position",
        "difficulty": "medium",
        "category": "Arrays & Strings",
        "description": (
            "Given a sorted list of integers `nums` and a target value `target`, return the starting and ending "
            "position of the target in the list. If the target is not found, return [-1, -1].\n\n"
            "**Example:**\n```\nInput: [5, 7, 7, 8, 8, 10], 8\nOutput: [3, 4]\n```"
        ),
        "starter_code": {
            "python": _py("def search_range(nums: list, target: int) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function searchRange(nums, target) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc searchRange(nums []int, target int) []int {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn search_range(nums: Vec<i32>, target: i32) -> Vec<i32> {\n    // Your code here\n    vec![-1, -1]\n}"),
        },
        "test_cases": [
            {"input": "[5, 7, 7, 8, 8, 10], 8", "expected": "[3, 4]"},
            {"input": "[5, 7, 7, 8, 8, 10], 6", "expected": "[-1, -1]"},
            {"input": "[], 0", "expected": "[-1, -1]"},
        ],
        "hints": [
            "Use binary search to find the leftmost occurrence, then binary search for the rightmost.",
            "For the leftmost: when nums[mid] == target, keep searching left.",
            "For the rightmost: when nums[mid] == target, keep searching right.",
        ],
        "solution": {
            "python": _py(
                "def search_range(nums: list, target: int) -> list:\n"
                "    def find_left():\n"
                "        lo, hi = 0, len(nums) - 1\n"
                "        while lo <= hi:\n"
                "            mid = (lo + hi) // 2\n"
                "            if nums[mid] < target:\n"
                "                lo = mid + 1\n"
                "            else:\n"
                "                hi = mid - 1\n"
                "        return lo\n"
                "    def find_right():\n"
                "        lo, hi = 0, len(nums) - 1\n"
                "        while lo <= hi:\n"
                "            mid = (lo + hi) // 2\n"
                "            if nums[mid] <= target:\n"
                "                lo = mid + 1\n"
                "            else:\n"
                "                hi = mid - 1\n"
                "        return hi\n"
                "    left = find_left()\n"
                "    right = find_right()\n"
                "    if left <= right and 0 <= left < len(nums) and nums[left] == target:\n"
                "        return [left, right]\n"
                "    return [-1, -1]"
            ),
        },
    },
    {
        "title": "Plus One",
        "difficulty": "easy",
        "category": "Arrays & Strings",
        "description": (
            "Given a non-empty list of decimal digits representing a non-negative integer, increment the integer by one.\n\n"
            "The digits are stored such that the most significant digit is at the head of the list.\n\n"
            "**Example:**\n```\nInput: [1, 2, 3]\nOutput: [1, 2, 4]\n\nInput: [9, 9]\nOutput: [1, 0, 0]\n```"
        ),
        "starter_code": {
            "python": _py("def plus_one(digits: list) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function plusOne(digits) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc plusOne(digits []int) []int {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn plus_one(digits: Vec<i32>) -> Vec<i32> {\n    // Your code here\n    vec![]\n}"),
        },
        "test_cases": [
            {"input": "[1, 2, 3]", "expected": "[1, 2, 4]"},
            {"input": "[9, 9]", "expected": "[1, 0, 0]"},
            {"input": "[9]", "expected": "[1, 0]"},
            {"input": "[0]", "expected": "[1]"},
        ],
        "hints": [
            "Start from the last digit and add 1. If the result is 10, set it to 0 and carry 1.",
            "If you finish the loop with a carry, insert 1 at the beginning.",
            "Handle the all-9s case where you need an extra digit.",
        ],
        "solution": {
            "python": _py(
                "def plus_one(digits: list) -> list:\n"
                "    n = len(digits)\n"
                "    for i in range(n - 1, -1, -1):\n"
                "        if digits[i] < 9:\n"
                "            digits[i] += 1\n"
                "            return digits\n"
                "        digits[i] = 0\n"
                "    return [1] + digits"
            ),
        },
    },
    {
        "title": "Trapping Rain Water",
        "difficulty": "hard",
        "category": "Arrays & Strings",
        "description": (
            "Given `n` non-negative integers representing an elevation map where the width of each bar is 1, "
            "compute how much water it can trap after raining.\n\n"
            "**Example:**\n```\nInput: [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]\nOutput: 6\n```"
        ),
        "starter_code": {
            "python": _py("def trap(height: list) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function trap(height) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc trap(height []int) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn trap(height: Vec<i32>) -> i32 {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "[0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]", "expected": "6"},
            {"input": "[4, 2, 0, 3, 2, 5]", "expected": "9"},
            {"input": "[1, 0, 1]", "expected": "1"},
        ],
        "hints": [
            "Use two pointers from both ends. Track the max height seen from left and right.",
            "Water trapped at position i = min(max_left, max_right) - height[i].",
            "Move the pointer that has the smaller max height.",
        ],
        "solution": {
            "python": _py(
                "def trap(height: list) -> int:\n"
                "    left, right = 0, len(height) - 1\n"
                "    left_max = right_max = 0\n"
                "    water = 0\n"
                "    while left < right:\n"
                "        if height[left] < height[right]:\n"
                "            if height[left] >= left_max:\n"
                "                left_max = height[left]\n"
                "            else:\n"
                "                water += left_max - height[left]\n"
                "            left += 1\n"
                "        else:\n"
                "            if height[right] >= right_max:\n"
                "                right_max = height[right]\n"
                "            else:\n"
                "                water += right_max - height[right]\n"
                "            right -= 1\n"
                "    return water"
            ),
        },
    },
    # ===================================================================
    # LINKED LISTS (5 challenges)
    # ===================================================================
    {
        "title": "Reverse Linked List",
        "difficulty": "easy",
        "category": "Linked Lists",
        "description": (
            "Given the head of a singly linked list (represented as a list), reverse the list and return it.\n\n"
            "**Example:**\n```\nInput: [1, 2, 3, 4, 5]\nOutput: [5, 4, 3, 2, 1]\n```"
        ),
        "starter_code": {
            "python": _py("def reverse_list(head: list) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function reverseList(head) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc reverseList(head []int) []int {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn reverse_list(head: Vec<i32>) -> Vec<i32> {\n    // Your code here\n    vec![]\n}"),
        },
        "test_cases": [
            {"input": "[1, 2, 3, 4, 5]", "expected": "[5, 4, 3, 2, 1]"},
            {"input": "[1, 2]", "expected": "[2, 1]"},
            {"input": "[]", "expected": "[]"},
        ],
        "hints": [
            "Simply reverse the list using slicing: head[::-1]",
            "For the linked list approach: use three pointers (prev, current, next).",
            "Iterate through, reversing the link direction at each step.",
        ],
        "solution": {
            "python": _py("def reverse_list(head: list) -> list:\n    return head[::-1]"),
        },
    },
    {
        "title": "Merge Two Sorted Lists",
        "difficulty": "easy",
        "category": "Linked Lists",
        "description": (
            "Given two sorted lists, merge them into one sorted list.\n\n"
            "**Example:**\n```\nInput: [1, 2, 4], [1, 3, 4]\nOutput: [1, 1, 2, 3, 4, 4]\n```"
        ),
        "starter_code": {
            "python": _py("def merge_two_lists(list1: list, list2: list) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function mergeTwoLists(list1, list2) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc mergeTwoLists(list1, list2 []int) []int {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn merge_two_lists(list1: Vec<i32>, list2: Vec<i32>) -> Vec<i32> {\n    // Your code here\n    vec![]\n}"),
        },
        "test_cases": [
            {"input": "[1, 2, 4], [1, 3, 4]", "expected": "[1, 1, 2, 3, 4, 4]"},
            {"input": "[], []", "expected": "[]"},
            {"input": "[], [0]", "expected": "[0]"},
        ],
        "hints": [
            "Use two pointers to iterate through both lists simultaneously.",
            "Compare elements and add the smaller one to the result.",
            "Append remaining elements after one list is exhausted.",
        ],
        "solution": {
            "python": _py(
                "def merge_two_lists(list1: list, list2: list) -> list:\n"
                "    result = []\n"
                "    i = j = 0\n"
                "    while i < len(list1) and j < len(list2):\n"
                "        if list1[i] <= list2[j]:\n"
                "            result.append(list1[i])\n"
                "            i += 1\n"
                "        else:\n"
                "            result.append(list2[j])\n"
                "            j += 1\n"
                "    result.extend(list1[i:])\n"
                "    result.extend(list2[j:])\n"
                "    return result"
            ),
        },
    },
    {
        "title": "Middle of the Linked List",
        "difficulty": "easy",
        "category": "Linked Lists",
        "description": (
            "Given the head of a singly linked list (represented as a list), return the middle node.\n\n"
            "If there are two middle nodes, return the second one.\n\n"
            "**Example:**\n```\nInput: [1, 2, 3, 4, 5]\nOutput: [3, 4, 5]\n\nInput: [1, 2, 3, 4, 5, 6]\nOutput: [4, 5, 6]\n```"
        ),
        "starter_code": {
            "python": _py("def middle_node(head: list) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function middleNode(head) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc middleNode(head []int) []int {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn middle_node(head: Vec<i32>) -> Vec<i32> {\n    // Your code here\n    vec![]\n}"),
        },
        "test_cases": [
            {"input": "[1, 2, 3, 4, 5]", "expected": "[3, 4, 5]"},
            {"input": "[1, 2, 3, 4, 5, 6]", "expected": "[4, 5, 6]"},
            {"input": "[1]", "expected": "[1]"},
        ],
        "hints": [
            "The middle index is len(head) // 2.",
            "For the two-pointer approach: slow moves 1 step, fast moves 2 steps.",
            "When fast reaches the end, slow is at the middle.",
        ],
        "solution": {
            "python": _py("def middle_node(head: list) -> list:\n    mid = len(head) // 2\n    return head[mid:]"),
        },
    },
    {
        "title": "Linked List Cycle Detection",
        "difficulty": "easy",
        "category": "Linked Lists",
        "description": (
            "Given a list of values, determine if there is a cycle. For simplicity, a cycle exists if any value "
            "appears more than once.\n\n"
            "**Example:**\n```\nInput: [3, 2, 0, -4] (with cycle back to index 1)\nOutput: True\n\nInput: [1, 2, 3, 4]\nOutput: False\n```"
        ),
        "starter_code": {
            "python": _py("def has_cycle(nums: list) -> bool:\n    # Your code here\n    pass"),
            "javascript": _js("function hasCycle(nums) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc hasCycle(nums []int) bool {\n    // Your code here\n    return false\n}"),
            "rust": _rs("pub fn has_cycle(nums: Vec<i32>) -> bool {\n    // Your code here\n    false\n}"),
        },
        "test_cases": [
            {"input": "[3, 2, 0, -4, 2]", "expected": "True"},
            {"input": "[1, 2, 3, 4]", "expected": "False"},
            {"input": "[1, 1]", "expected": "True"},
        ],
        "hints": [
            "Use a set to track seen values. If you encounter a value already in the set, there's a cycle.",
            "For Floyd's algorithm: use slow and fast pointers. If they meet, there's a cycle.",
            "The set approach is simpler: just check for duplicates.",
        ],
        "solution": {
            "python": _py(
                "def has_cycle(nums: list) -> bool:\n"
                "    seen = set()\n"
                "    for num in nums:\n"
                "        if num in seen:\n"
                "            return True\n"
                "        seen.add(num)\n"
                "    return False"
            ),
        },
    },
    {
        "title": "Remove Nth From End",
        "difficulty": "medium",
        "category": "Linked Lists",
        "description": (
            "Given a list and an integer `n`, remove the n-th node from the end of the list and return the list.\n\n"
            "**Example:**\n```\nInput: [1, 2, 3, 4, 5], 2\nOutput: [1, 2, 3, 5]\n\nInput: [1], 1\nOutput: []\n```"
        ),
        "starter_code": {
            "python": _py("def remove_nth_from_end(head: list, n: int) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function removeNthFromEnd(head, n) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc removeNthFromEnd(head []int, n int) []int {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn remove_nth_from_end(head: Vec<i32>, n: usize) -> Vec<i32> {\n    // Your code here\n    vec![]\n}"),
        },
        "test_cases": [
            {"input": "[1, 2, 3, 4, 5], 2", "expected": "[1, 2, 3, 5]"},
            {"input": "[1], 1", "expected": "[]"},
            {"input": "[1, 2], 1", "expected": "[1]"},
        ],
        "hints": [
            "The index to remove from the start is: len(head) - n.",
            "Create a new list excluding the element at that index.",
            "Use list slicing: head[:idx] + head[idx+1:].",
        ],
        "solution": {
            "python": _py(
                "def remove_nth_from_end(head: list, n: int) -> list:\n"
                "    if not head:\n"
                "        return head\n"
                "    idx = len(head) - n\n"
                "    return head[:idx] + head[idx + 1:]"
            ),
        },
    },
    # ===================================================================
    # TREES (5 challenges)
    # ===================================================================
    {
        "title": "Maximum Depth of Binary Tree",
        "difficulty": "easy",
        "category": "Trees",
        "description": (
            "Given the root of a binary tree (represented as a list using level-order traversal with None for "
            "missing nodes), return its maximum depth.\n\n"
            "**Example:**\n```\nInput: [3, 9, 20, None, None, 15, 7]\nOutput: 3\nExplanation: The tree has depth 3.\n```"
        ),
        "starter_code": {
            "python": _py("def max_depth(root: list) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function maxDepth(root) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc maxDepth(root []interface{}) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn max_depth(root: Vec<Option<i32>>) -> usize {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "[3, 9, 20, None, None, 15, 7]", "expected": "3"},
            {"input": "[1, None, 2]", "expected": "2"},
            {"input": "[]", "expected": "0"},
            {"input": "[0]", "expected": "1"},
        ],
        "hints": [
            "The depth of a level-order array can be calculated by finding the deepest level.",
            "For index i (0-based), its children are at 2*i+1 and 2*i+2.",
            "Use BFS: count levels as you traverse.",
        ],
        "solution": {
            "python": _py(
                "def max_depth(root: list) -> int:\n"
                "    if not root:\n"
                "        return 0\n"
                "    depth = 0\n"
                "    level = [root]\n"
                "    while level:\n"
                "        depth += 1\n"
                "        next_level = []\n"
                "        for node in level:\n"
                "            idx = level.index(node)\n"
                "            parent_idx = root.index(node) if node is not None else -1\n"
                "        # Simpler: use index-based approach\n"
                "        break\n"
                "    # Recalculate using index math\n"
                "    depth = 0\n"
                "    n = len(root)\n"
                "    i = 0\n"
                "    while i < n:\n"
                "        depth += 1\n"
                "        next_start = 2 ** depth - 1\n"
                "        if next_start >= n:\n"
                "            break\n"
                "        i = next_start\n"
                "    return depth"
            ),
        },
    },
    {
        "title": "Invert Binary Tree",
        "difficulty": "easy",
        "category": "Trees",
        "description": (
            "Given the root of a binary tree (represented as a list using level-order traversal), invert the tree "
            "and return the inverted level-order list.\n\n"
            "**Example:**\n```\nInput: [4, 2, 7, 1, 3, 6, 9]\nOutput: [4, 7, 2, 9, 6, 3, 1]\n```"
        ),
        "starter_code": {
            "python": _py("def invert_tree(root: list) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function invertTree(root) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc invertTree(root []interface{}) []interface{} {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn invert_tree(root: Vec<Option<i32>>) -> Vec<Option<i32>> {\n    // Your code here\n    vec![]\n}"),
        },
        "test_cases": [
            {"input": "[4, 2, 7, 1, 3, 6, 9]", "expected": "[4, 7, 2, 9, 6, 3, 1]"},
            {"input": "[2, 1, 3]", "expected": "[2, 3, 1]"},
            {"input": "[]", "expected": "[]"},
        ],
        "hints": [
            "Swap the left and right children at each level.",
            "For a level-order array, swap elements at indices 2*i+1 and 2*i+2 for each node i.",
            "Process level by level from top to bottom.",
        ],
        "solution": {
            "python": _py(
                "def invert_tree(root: list) -> list:\n"
                "    if not root:\n"
                "        return []\n"
                "    result = list(root)\n"
                "    for i in range(len(result)):\n"
                "        left = 2 * i + 1\n"
                "        right = 2 * i + 2\n"
                "        if left < len(result) and right < len(result):\n"
                "            result[left], result[right] = result[right], result[left]\n"
                "    return result"
            ),
        },
    },
    {
        "title": "Same Tree",
        "difficulty": "easy",
        "category": "Trees",
        "description": (
            "Given two binary trees (represented as level-order lists), check if they are the same.\n\n"
            "Two binary trees are the same if they are structurally identical and the nodes have the same values.\n\n"
            "**Example:**\n```\nInput: [1, 2, 3], [1, 2, 3]\nOutput: True\n\nInput: [1, 2], [1, None, 2]\nOutput: False\n```"
        ),
        "starter_code": {
            "python": _py("def is_same_tree(p: list, q: list) -> bool:\n    # Your code here\n    pass"),
            "javascript": _js("function isSameTree(p, q) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc isSameTree(p, q []interface{}) bool {\n    // Your code here\n    return false\n}"),
            "rust": _rs("pub fn is_same_tree(p: Vec<Option<i32>>, q: Vec<Option<i32>>) -> bool {\n    // Your code here\n    false\n}"),
        },
        "test_cases": [
            {"input": "[1, 2, 3], [1, 2, 3]", "expected": "True"},
            {"input": "[1, 2], [1, None, 2]", "expected": "False"},
            {"input": "[], []", "expected": "True"},
        ],
        "hints": [
            "Simply compare the two lists element by element.",
            "Pad the shorter list with None values to match lengths.",
            "Every element at each position must match.",
        ],
        "solution": {
            "python": _py(
                "def is_same_tree(p: list, q: list) -> bool:\n"
                "    max_len = max(len(p), len(q))\n"
                "    p_ext = list(p) + [None] * (max_len - len(p))\n"
                "    q_ext = list(q) + [None] * (max_len - len(q))\n"
                "    return p_ext == q_ext"
            ),
        },
    },
    {
        "title": "Path Sum",
        "difficulty": "easy",
        "category": "Trees",
        "description": (
            "Given the root of a binary tree (level-order list) and an integer `target_sum`, return True if the "
            "tree has a root-to-leaf path such that the sum of the values along the path equals target_sum.\n\n"
            "A leaf is a node with no children.\n\n"
            "**Example:**\n```\nInput: [5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], 22\nOutput: True\nExplanation: 5 -> 4 -> 11 -> 2 = 22\n```"
        ),
        "starter_code": {
            "python": _py("def has_path_sum(root: list, target_sum: int) -> bool:\n    # Your code here\n    pass"),
            "javascript": _js("function hasPathSum(root, targetSum) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc hasPathSum(root []interface{}, targetSum int) bool {\n    // Your code here\n    return false\n}"),
            "rust": _rs("pub fn has_path_sum(root: Vec<Option<i32>>, target_sum: i32) -> bool {\n    // Your code here\n    false\n}"),
        },
        "test_cases": [
            {"input": "[5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], 22", "expected": "True"},
            {"input": "[1, 2, 3], 5", "expected": "False"},
            {"input": "[], 0", "expected": "False"},
        ],
        "hints": [
            "Use DFS: traverse from root, accumulating the sum.",
            "At each node, subtract the node value from target_sum.",
            "When you reach a leaf (both children are None), check if remaining sum is 0.",
        ],
        "solution": {
            "python": _py(
                "def has_path_sum(root: list, target_sum: int) -> bool:\n"
                "    if not root or root[0] is None:\n"
                "        return False\n"
                "    def dfs(idx, remaining):\n"
                "        if idx >= len(root) or root[idx] is None:\n"
                "            return False\n"
                "        remaining -= root[idx]\n"
                "        left = 2 * idx + 1\n"
                "        right = 2 * idx + 2\n"
                "        has_left = left < len(root) and root[left] is not None\n"
                "        has_right = right < len(root) and root[right] is not None\n"
                "        if not has_left and not has_right:\n"
                "            return remaining == 0\n"
                "        return dfs(left, remaining) or dfs(right, remaining)\n"
                "    return dfs(0, target_sum)"
            ),
        },
    },
    {
        "title": "Level Order Traversal",
        "difficulty": "medium",
        "category": "Trees",
        "description": (
            "Given the root of a binary tree (level-order list), return the level order traversal as a list of lists.\n\n"
            "**Example:**\n```\nInput: [3, 9, 20, None, None, 15, 7]\nOutput: [[3], [9, 20], [15, 7]]\n```"
        ),
        "starter_code": {
            "python": _py("def level_order(root: list) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function levelOrder(root) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc levelOrder(root []interface{}) [][]interface{} {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn level_order(root: Vec<Option<i32>>) -> Vec<Vec<Option<i32>>> {\n    // Your code here\n    vec![]\n}"),
        },
        "test_cases": [
            {"input": "[3, 9, 20, None, None, 15, 7]", "expected": "[[3], [9, 20], [15, 7]]"},
            {"input": "[1]", "expected": "[[1]]"},
            {"input": "[]", "expected": "[]"},
        ],
        "hints": [
            "Level d starts at index 2^d - 1 and has at most 2^d elements.",
            "Iterate level by level, collecting non-None values.",
            "Stop when the start index exceeds the list length.",
        ],
        "solution": {
            "python": _py(
                "def level_order(root: list) -> list:\n"
                "    if not root:\n"
                "        return []\n"
                "    result = []\n"
                "    level_start = 0\n"
                "    level_size = 1\n"
                "    while level_start < len(root):\n"
                "        level = root[level_start:level_start + level_size]\n"
                "        level = [v for v in level if v is not None]\n"
                "        if not level and level_start > 0:\n"
                "            break\n"
                "        result.append(level)\n"
                "        level_start += level_size\n"
                "        level_size *= 2\n"
                "    return result"
            ),
        },
    },
    # ===================================================================
    # DYNAMIC PROGRAMMING (5 challenges)
    # ===================================================================
    {
        "title": "Climbing Stairs",
        "difficulty": "easy",
        "category": "Dynamic Programming",
        "description": (
            "You are climbing a staircase. It takes `n` steps to reach the top. Each time you can either climb "
            "1 or 2 steps. In how many distinct ways can you climb to the top?\n\n"
            "**Example:**\n```\nInput: 3\nOutput: 3\nExplanation: 1+1+1, 1+2, 2+1\n```"
        ),
        "starter_code": {
            "python": _py("def climb_stairs(n: int) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function climbStairs(n) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc climbStairs(n int) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn climb_stairs(n: usize) -> usize {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "2", "expected": "2"},
            {"input": "3", "expected": "3"},
            {"input": "1", "expected": "1"},
            {"input": "10", "expected": "89"},
        ],
        "hints": [
            "This is essentially the Fibonacci sequence: ways(n) = ways(n-1) + ways(n-2).",
            "Base cases: ways(1) = 1, ways(2) = 2.",
            "Use iteration with two variables to avoid recursion overhead.",
        ],
        "solution": {
            "python": _py(
                "def climb_stairs(n: int) -> int:\n"
                "    if n <= 2:\n"
                "        return n\n"
                "    a, b = 1, 2\n"
                "    for _ in range(3, n + 1):\n"
                "        a, b = b, a + b\n"
                "    return b"
            ),
        },
    },
    {
        "title": "Coin Change",
        "difficulty": "medium",
        "category": "Dynamic Programming",
        "description": (
            "Given an integer list `coins` representing coins of different denominations and an integer `amount`, "
            "return the fewest number of coins needed to make up that amount. Return -1 if it's not possible.\n\n"
            "**Example:**\n```\nInput: [1, 2, 5], 11\nOutput: 3\nExplanation: 5 + 5 + 1 = 11\n```"
        ),
        "starter_code": {
            "python": _py("def coin_change(coins: list, amount: int) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function coinChange(coins, amount) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc coinChange(coins []int, amount int) int {\n    // Your code here\n    return -1\n}"),
            "rust": _rs("pub fn coin_change(coins: Vec<i32>, amount: i32) -> i32 {\n    // Your code here\n    -1\n}"),
        },
        "test_cases": [
            {"input": "[1, 2, 5], 11", "expected": "3"},
            {"input": "[2], 3", "expected": "-1"},
            {"input": "[1], 0", "expected": "0"},
        ],
        "hints": [
            "Use dynamic programming: dp[i] = minimum coins to make amount i.",
            "Initialize dp[0] = 0 and dp[others] = infinity (or amount + 1).",
            "For each coin, update dp[i] = min(dp[i], dp[i - coin] + 1).",
        ],
        "solution": {
            "python": _py(
                "def coin_change(coins: list, amount: int) -> int:\n"
                "    dp = [amount + 1] * (amount + 1)\n"
                "    dp[0] = 0\n"
                "    for i in range(1, amount + 1):\n"
                "        for coin in coins:\n"
                "            if coin <= i:\n"
                "                dp[i] = min(dp[i], dp[i - coin] + 1)\n"
                "    return dp[amount] if dp[amount] <= amount else -1"
            ),
        },
    },
    {
        "title": "Longest Common Subsequence",
        "difficulty": "medium",
        "category": "Dynamic Programming",
        "description": (
            "Given two strings `text1` and `text2`, return the length of their longest common subsequence.\n\n"
            "A subsequence is a sequence that can be derived from a string by deleting some characters without "
            "changing the order of the remaining characters.\n\n"
            "**Example:**\n```\nInput: 'abcde', 'ace'\nOutput: 3\nExplanation: 'ace' is the longest common subsequence.\n```"
        ),
        "starter_code": {
            "python": _py("def longest_common_subsequence(text1: str, text2: str) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function longestCommonSubsequence(text1, text2) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc longestCommonSubsequence(text1, text2 string) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn longest_common_subsequence(text1: &str, text2: &str) -> usize {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "abcde, ace", "expected": "3"},
            {"input": "abc, abc", "expected": "3"},
            {"input": "abc, def", "expected": "0"},
        ],
        "hints": [
            "Use a 2D DP table: dp[i][j] = LCS of text1[:i] and text2[:j].",
            "If text1[i-1] == text2[j-1]: dp[i][j] = dp[i-1][j-1] + 1.",
            "Otherwise: dp[i][j] = max(dp[i-1][j], dp[i][j-1]).",
        ],
        "solution": {
            "python": _py(
                "def longest_common_subsequence(text1: str, text2: str) -> int:\n"
                "    m, n = len(text1), len(text2)\n"
                "    dp = [[0] * (n + 1) for _ in range(m + 1)]\n"
                "    for i in range(1, m + 1):\n"
                "        for j in range(1, n + 1):\n"
                "            if text1[i - 1] == text2[j - 1]:\n"
                "                dp[i][j] = dp[i - 1][j - 1] + 1\n"
                "            else:\n"
                "                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])\n"
                "    return dp[m][n]"
            ),
        },
    },
    {
        "title": "House Robber",
        "difficulty": "medium",
        "category": "Dynamic Programming",
        "description": (
            "Given an integer list `nums` representing the amount of money at each house, return the maximum "
            "amount of money you can rob without robbing two adjacent houses.\n\n"
            "**Example:**\n```\nInput: [1, 2, 3, 1]\nOutput: 4\nExplanation: Rob house 1 (1) and house 3 (3) = 4.\n```"
        ),
        "starter_code": {
            "python": _py("def rob(nums: list) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function rob(nums) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc rob(nums []int) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn rob(nums: Vec<i32>) -> i32 {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "[1, 2, 3, 1]", "expected": "4"},
            {"input": "[2, 7, 9, 3, 1]", "expected": "12"},
            {"input": "[1]", "expected": "1"},
        ],
        "hints": [
            "At each house, you have two choices: rob it (add to dp[i-2]) or skip it (take dp[i-1]).",
            "dp[i] = max(dp[i-1], dp[i-2] + nums[i]).",
            "You only need two variables to track the previous two states.",
        ],
        "solution": {
            "python": _py(
                "def rob(nums: list) -> int:\n"
                "    if not nums:\n"
                "        return 0\n"
                "    if len(nums) == 1:\n"
                "        return nums[0]\n"
                "    prev2, prev1 = 0, nums[0]\n"
                "    for i in range(1, len(nums)):\n"
                "        curr = max(prev1, prev2 + nums[i])\n"
                "        prev2, prev1 = prev1, curr\n"
                "    return prev1"
            ),
        },
    },
    {
        "title": "Edit Distance",
        "difficulty": "medium",
        "category": "Dynamic Programming",
        "description": (
            "Given two strings `word1` and `word2`, return the minimum number of operations required to convert "
            "word1 to word2. Operations: insert, delete, or replace a character.\n\n"
            "**Example:**\n```\nInput: 'horse', 'ros'\nOutput: 3\nExplanation: horse -> rorse (replace) -> rose (remove) -> ros (remove)\n```"
        ),
        "starter_code": {
            "python": _py("def min_distance(word1: str, word2: str) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function minDistance(word1, word2) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc minDistance(word1, word2 string) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn min_distance(word1: &str, word2: &str) -> usize {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "horse, ros", "expected": "3"},
            {"input": "intention, execution", "expected": "5"},
            {"input": ", ", "expected": "0"},
        ],
        "hints": [
            "Use a 2D DP table: dp[i][j] = edit distance between word1[:i] and word2[:j].",
            "If characters match: dp[i][j] = dp[i-1][j-1].",
            "Otherwise: dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]).",
        ],
        "solution": {
            "python": _py(
                "def min_distance(word1: str, word2: str) -> int:\n"
                "    m, n = len(word1), len(word2)\n"
                "    dp = [[0] * (n + 1) for _ in range(m + 1)]\n"
                "    for i in range(m + 1):\n"
                "        dp[i][0] = i\n"
                "    for j in range(n + 1):\n"
                "        dp[0][j] = j\n"
                "    for i in range(1, m + 1):\n"
                "        for j in range(1, n + 1):\n"
                "            if word1[i-1] == word2[j-1]:\n"
                "                dp[i][j] = dp[i-1][j-1]\n"
                "            else:\n"
                "                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])\n"
                "    return dp[m][n]"
            ),
        },
    },
    # ===================================================================
    # SORTING & SEARCHING (5 challenges)
    # ===================================================================
    {
        "title": "Binary Search",
        "difficulty": "easy",
        "category": "Sorting & Searching",
        "description": (
            "Given a sorted list of integers `nums` and a target value, return the index of the target. "
            "If the target is not found, return -1.\n\n"
            "**Example:**\n```\nInput: [-1, 0, 3, 5, 9, 12], 9\nOutput: 4\n\nInput: [-1, 0, 3, 5, 9, 12], 2\nOutput: -1\n```"
        ),
        "starter_code": {
            "python": _py("def binary_search(nums: list, target: int) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function binarySearch(nums, target) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc binarySearch(nums []int, target int) int {\n    // Your code here\n    return -1\n}"),
            "rust": _rs("pub fn binary_search(nums: Vec<i32>, target: i32) -> i32 {\n    // Your code here\n    -1\n}"),
        },
        "test_cases": [
            {"input": "[-1, 0, 3, 5, 9, 12], 9", "expected": "4"},
            {"input": "[-1, 0, 3, 5, 9, 12], 2", "expected": "-1"},
            {"input": "[5], 5", "expected": "0"},
        ],
        "hints": [
            "Use two pointers: left = 0, right = len(nums) - 1.",
            "Calculate mid = (left + right) // 2 and compare with target.",
            "If nums[mid] < target, search right half; otherwise search left half.",
        ],
        "solution": {
            "python": _py(
                "def binary_search(nums: list, target: int) -> int:\n"
                "    left, right = 0, len(nums) - 1\n"
                "    while left <= right:\n"
                "        mid = (left + right) // 2\n"
                "        if nums[mid] == target:\n"
                "            return mid\n"
                "        elif nums[mid] < target:\n"
                "            left = mid + 1\n"
                "        else:\n"
                "            right = mid - 1\n"
                "    return -1"
            ),
        },
    },
    {
        "title": "Search Insert Position",
        "difficulty": "easy",
        "category": "Sorting & Searching",
        "description": (
            "Given a sorted list of distinct integers and a target value, return the index if the target is found. "
            "If not, return the index where it would be if inserted in order.\n\n"
            "**Example:**\n```\nInput: [1, 3, 5, 6], 5\nOutput: 2\n\nInput: [1, 3, 5, 6], 2\nOutput: 1\n```"
        ),
        "starter_code": {
            "python": _py("def search_insert(nums: list, target: int) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function searchInsert(nums, target) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc searchInsert(nums []int, target int) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn search_insert(nums: Vec<i32>, target: i32) -> usize {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "[1, 3, 5, 6], 5", "expected": "2"},
            {"input": "[1, 3, 5, 6], 2", "expected": "1"},
            {"input": "[1, 3, 5, 6], 7", "expected": "4"},
            {"input": "[1], 0", "expected": "0"},
        ],
        "hints": [
            "Use binary search. When the loop ends, left points to the insert position.",
            "The loop condition is left <= right. When it exits, left is the answer.",
            "This is the same as finding the lower bound.",
        ],
        "solution": {
            "python": _py(
                "def search_insert(nums: list, target: int) -> int:\n"
                "    left, right = 0, len(nums) - 1\n"
                "    while left <= right:\n"
                "        mid = (left + right) // 2\n"
                "        if nums[mid] == target:\n"
                "            return mid\n"
                "        elif nums[mid] < target:\n"
                "            left = mid + 1\n"
                "        else:\n"
                "            right = mid - 1\n"
                "    return left"
            ),
        },
    },
    {
        "title": "First Bad Version",
        "difficulty": "easy",
        "category": "Sorting & Searching",
        "description": (
            "You are a product manager and want to find the first bad version of a product. Given `n` versions "
            "(1 to n) and an API `isBad(version)` that returns True if the version is bad, find the first bad version.\n\n"
            "The function receives `n` and a list of bad versions.\n\n"
            "**Example:**\n```\nInput: n=5, bad_versions=[4, 5]\nOutput: 4\n```"
        ),
        "starter_code": {
            "python": _py("def first_bad_version(n: int, bad_versions: list) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function firstBadVersion(n, badVersions) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc firstBadVersion(n int, badVersions []int) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn first_bad_version(n: i32, bad_versions: Vec<i32>) -> i32 {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "5, [4, 5]", "expected": "4"},
            {"input": "1, [1]", "expected": "1"},
            {"input": "10, [7, 8, 9, 10]", "expected": "7"},
        ],
        "hints": [
            "Use binary search on the range [1, n].",
            "If version mid is bad, the first bad version is at mid or earlier.",
            "If version mid is good, the first bad version is after mid.",
        ],
        "solution": {
            "python": _py(
                "def first_bad_version(n: int, bad_versions: list) -> int:\n"
                "    bad_set = set(bad_versions)\n"
                "    left, right = 1, n\n"
                "    while left < right:\n"
                "        mid = (left + right) // 2\n"
                "        if mid in bad_set:\n"
                "            right = mid\n"
                "        else:\n"
                "            left = mid + 1\n"
                "    return left"
            ),
        },
    },
    {
        "title": "Merge Sort",
        "difficulty": "medium",
        "category": "Sorting & Searching",
        "description": (
            "Implement the merge sort algorithm. Given a list of integers, return a new sorted list.\n\n"
            "**Example:**\n```\nInput: [38, 27, 43, 3, 9, 82, 10]\nOutput: [3, 9, 10, 27, 38, 43, 82]\n```"
        ),
        "starter_code": {
            "python": _py("def merge_sort(nums: list) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function mergeSort(nums) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc mergeSort(nums []int) []int {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn merge_sort(nums: Vec<i32>) -> Vec<i32> {\n    // Your code here\n    vec![]\n}"),
        },
        "test_cases": [
            {"input": "[38, 27, 43, 3, 9, 82, 10]", "expected": "[3, 9, 10, 27, 38, 43, 82]"},
            {"input": "[5, 4, 3, 2, 1]", "expected": "[1, 2, 3, 4, 5]"},
            {"input": "[]", "expected": "[]"},
        ],
        "hints": [
            "Divide the list into two halves, recursively sort each half, then merge.",
            "The merge step combines two sorted lists into one sorted list.",
            "Base case: a list of 0 or 1 elements is already sorted.",
        ],
        "solution": {
            "python": _py(
                "def merge_sort(nums: list) -> list:\n"
                "    if len(nums) <= 1:\n"
                "        return list(nums)\n"
                "    mid = len(nums) // 2\n"
                "    left = merge_sort(nums[:mid])\n"
                "    right = merge_sort(nums[mid:])\n"
                "    result = []\n"
                "    i = j = 0\n"
                "    while i < len(left) and j < len(right):\n"
                "        if left[i] <= right[j]:\n"
                "            result.append(left[i])\n"
                "            i += 1\n"
                "        else:\n"
                "            result.append(right[j])\n"
                "            j += 1\n"
                "    result.extend(left[i:])\n"
                "    result.extend(right[j:])\n"
                "    return result"
            ),
        },
    },
    {
        "title": "Quick Sort",
        "difficulty": "medium",
        "category": "Sorting & Searching",
        "description": (
            "Implement the quick sort algorithm. Given a list of integers, return a new sorted list.\n\n"
            "**Example:**\n```\nInput: [10, 7, 8, 9, 1, 5]\nOutput: [1, 5, 7, 8, 9, 10]\n```"
        ),
        "starter_code": {
            "python": _py("def quick_sort(nums: list) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function quickSort(nums) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc quickSort(nums []int) []int {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn quick_sort(nums: Vec<i32>) -> Vec<i32> {\n    // Your code here\n    vec![]\n}"),
        },
        "test_cases": [
            {"input": "[10, 7, 8, 9, 1, 5]", "expected": "[1, 5, 7, 8, 9, 10]"},
            {"input": "[3, 1, 4, 1, 5, 9, 2, 6]", "expected": "[1, 1, 2, 3, 4, 5, 6, 9]"},
            {"input": "[]", "expected": "[]"},
        ],
        "hints": [
            "Pick a pivot element (e.g., the last element).",
            "Partition the array into elements less than, equal to, and greater than the pivot.",
            "Recursively sort the left and right partitions.",
        ],
        "solution": {
            "python": _py(
                "def quick_sort(nums: list) -> list:\n"
                "    if len(nums) <= 1:\n"
                "        return list(nums)\n"
                "    pivot = nums[-1]\n"
                "    left = [x for x in nums[:-1] if x <= pivot]\n"
                "    right = [x for x in nums[:-1] if x > pivot]\n"
                "    return quick_sort(left) + [pivot] + quick_sort(right)"
            ),
        },
    },
    # ===================================================================
    # MATH (5 challenges)
    # ===================================================================
    {
        "title": "Pow(x, n)",
        "difficulty": "medium",
        "category": "Math",
        "description": (
            "Implement `pow(x, n)`, which calculates x raised to the power n (i.e., x^n).\n\n"
            "**Example:**\n```\nInput: x=2.0, n=10\nOutput: 1024.0\n\nInput: x=2.0, n=-2\nOutput: 0.25\n```"
        ),
        "starter_code": {
            "python": _py("def my_pow(x: float, n: int) -> float:\n    # Your code here\n    pass"),
            "javascript": _js("function myPow(x, n) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc myPow(x float64, n int) float64 {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn my_pow(x: f64, n: i32) -> f64 {\n    // Your code here\n    0.0\n}"),
        },
        "test_cases": [
            {"input": "2.0, 10", "expected": "1024.0"},
            {"input": "2.0, -2", "expected": "0.25"},
            {"input": "2.0, 0", "expected": "1.0"},
        ],
        "hints": [
            "Use fast exponentiation (binary exponentiation): x^n = (x^(n/2))^2 if n is even.",
            "Handle negative n by computing 1 / x^(-n).",
            "This reduces the time complexity from O(n) to O(log n).",
        ],
        "solution": {
            "python": _py(
                "def my_pow(x: float, n: int) -> float:\n"
                "    if n < 0:\n"
                "        x = 1 / x\n"
                "        n = -n\n"
                "    result = 1.0\n"
                "    while n > 0:\n"
                "        if n % 2 == 1:\n"
                "            result *= x\n"
                "        x *= x\n"
                "        n //= 2\n"
                "    return result"
            ),
        },
    },
    {
        "title": "Sqrt(x)",
        "difficulty": "easy",
        "category": "Math",
        "description": (
            "Given a non-negative integer `x`, return the square root of `x` rounded down to the nearest integer.\n\n"
            "**Example:**\n```\nInput: 4\nOutput: 2\n\nInput: 8\nOutput: 2\nExplanation: sqrt(8) = 2.828..., rounded down is 2.\n```"
        ),
        "starter_code": {
            "python": _py("def my_sqrt(x: int) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function mySqrt(x) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc mySqrt(x int) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn my_sqrt(x: i32) -> i32 {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "4", "expected": "2"},
            {"input": "8", "expected": "2"},
            {"input": "0", "expected": "0"},
            {"input": "1", "expected": "1"},
        ],
        "hints": [
            "Use binary search on the range [0, x].",
            "Find the largest integer mid such that mid * mid <= x.",
            "Be careful with integer overflow: use mid <= x // mid instead of mid * mid <= x.",
        ],
        "solution": {
            "python": _py(
                "def my_sqrt(x: int) -> int:\n"
                "    if x < 2:\n"
                "        return x\n"
                "    left, right = 1, x // 2\n"
                "    while left <= right:\n"
                "        mid = (left + right) // 2\n"
                "        if mid <= x // mid:\n"
                "            left = mid + 1\n"
                "        else:\n"
                "            right = mid - 1\n"
                "    return right"
            ),
        },
    },
    {
        "title": "Reverse Integer",
        "difficulty": "medium",
        "category": "Math",
        "description": (
            "Given a signed 32-bit integer `x`, return `x` with its digits reversed. If reversing causes the "
            "value to go outside the range [-2^31, 2^31 - 1], return 0.\n\n"
            "**Example:**\n```\nInput: 123\nOutput: 321\n\nInput: -123\nOutput: -321\n\nInput: 120\nOutput: 21\n```"
        ),
        "starter_code": {
            "python": _py("def reverse_integer(x: int) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function reverseInteger(x) {\n    // Your code here\n}"),
            "go": _go("package main\n\nimport \"math\"\n\nfunc reverseInteger(x int) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn reverse_integer(x: i32) -> i32 {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "123", "expected": "321"},
            {"input": "-123", "expected": "-321"},
            {"input": "120", "expected": "21"},
            {"input": "0", "expected": "0"},
        ],
        "hints": [
            "Extract digits one by one using modulo 10 and division by 10.",
            "Build the reversed number: rev = rev * 10 + digit.",
            "Check for overflow before multiplying by 10.",
        ],
        "solution": {
            "python": _py(
                "def reverse_integer(x: int) -> int:\n"
                "    INT_MIN, INT_MAX = -2**31, 2**31 - 1\n"
                "    rev = 0\n"
                "    sign = -1 if x < 0 else 1\n"
                "    x = abs(x)\n"
                "    while x != 0:\n"
                "        digit = x % 10\n"
                "        x //= 10\n"
                "        if rev > (INT_MAX - digit) // 10:\n"
                "            return 0\n"
                "        rev = rev * 10 + digit\n"
                "    return sign * rev"
            ),
        },
    },
    {
        "title": "Roman to Integer",
        "difficulty": "easy",
        "category": "Math",
        "description": (
            "Given a Roman numeral string, convert it to an integer.\n\n"
            "Roman numerals: I=1, V=5, X=10, L=50, C=100, D=500, M=1000.\n"
            "Subtraction cases: IV=4, IX=9, XL=40, XC=90, CD=400, CM=900.\n\n"
            "**Example:**\n```\nInput: 'III'\nOutput: 3\n\nInput: 'MCMXCIV'\nOutput: 1994\n```"
        ),
        "starter_code": {
            "python": _py("def roman_to_int(s: str) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function romanToInt(s) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc romanToInt(s string) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn roman_to_int(s: &str) -> i32 {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "III", "expected": "3"},
            {"input": "IV", "expected": "4"},
            {"input": "MCMXCIV", "expected": "1994"},
            {"input": "LVIII", "expected": "58"},
        ],
        "hints": [
            "Create a mapping of Roman symbols to values.",
            "Scan from left to right. If a smaller value precedes a larger value, subtract it.",
            "Otherwise, add the value to the total.",
        ],
        "solution": {
            "python": _py(
                "def roman_to_int(s: str) -> int:\n"
                "    roman = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}\n"
                "    total = 0\n"
                "    for i in range(len(s)):\n"
                "        if i + 1 < len(s) and roman[s[i]] < roman[s[i + 1]]:\n"
                "            total -= roman[s[i]]\n"
                "        else:\n"
                "            total += roman[s[i]]\n"
                "    return total"
            ),
        },
    },
    {
        "title": "Happy Number",
        "difficulty": "easy",
        "category": "Math",
        "description": (
            "A happy number is a number defined by the following process: Starting with any positive integer, "
            "replace the number by the sum of the squares of its digits, and repeat. If the process ends with 1, "
            "the number is happy.\n\n"
            "**Example:**\n```\nInput: 19\nOutput: True\nExplanation: 19 -> 82 -> 68 -> 100 -> 1\n\nInput: 2\nOutput: False\n```"
        ),
        "starter_code": {
            "python": _py("def is_happy(n: int) -> bool:\n    # Your code here\n    pass"),
            "javascript": _js("function isHappy(n) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc isHappy(n int) bool {\n    // Your code here\n    return false\n}"),
            "rust": _rs("pub fn is_happy(n: i32) -> bool {\n    // Your code here\n    false\n}"),
        },
        "test_cases": [
            {"input": "19", "expected": "True"},
            {"input": "2", "expected": "False"},
            {"input": "1", "expected": "True"},
            {"input": "7", "expected": "True"},
        ],
        "hints": [
            "Use Floyd's cycle detection (slow and fast pointers) or a set to detect cycles.",
            "If we reach 1, it's happy. If we detect a cycle (not including 1), it's not.",
            "The sum of squares of digits function: sum(int(d)**2 for d in str(n)).",
        ],
        "solution": {
            "python": _py(
                "def is_happy(n: int) -> bool:\n"
                "    def get_next(num):\n"
                "        total = 0\n"
                "        while num > 0:\n"
                "            digit = num % 10\n"
                "            total += digit * digit\n"
                "            num //= 10\n"
                "        return total\n"
                "    seen = set()\n"
                "    while n != 1 and n not in seen:\n"
                "        seen.add(n)\n"
                "        n = get_next(n)\n"
                "    return n == 1"
            ),
        },
    },
    # ===================================================================
    # ADVANCED (5 challenges)
    # ===================================================================
    {
        "title": "LRU Cache",
        "difficulty": "medium",
        "category": "Advanced",
        "description": (
            "Design an LRU (Least Recently Used) cache. Implement `lru_cache(operations)` where operations is a "
            "list of [operation, key, value] tuples.\n\n"
            "Operations:\n"
            "- ['put', key, value]: Insert/update key-value pair\n"
            "- ['get', key]: Return value or -1 if not found\n\n"
            "The cache has a fixed capacity. When full, evict the least recently used item.\n\n"
            "**Example:**\n```\nInput: [['put', 1, 1], ['put', 2, 2], ['get', 1], ['put', 3, 3], ['get', 2]], 2\nOutput: [None, None, 1, None, -1]\n```"
        ),
        "starter_code": {
            "python": _py("def lru_cache(operations: list, capacity: int) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function lruCache(operations, capacity) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc lruCache(operations [][]interface{}, capacity int) []interface{} {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn lru_cache(operations: Vec<Vec<i32>>, capacity: usize) -> Vec<Option<i32>> {\n    // Your code here\n    vec![]\n}"),
        },
        "test_cases": [
            {"input": "[['put', 1, 1], ['put', 2, 2], ['get', 1], ['put', 3, 3], ['get', 2]], 2", "expected": "[None, None, 1, None, -1]"},
            {"input": "[['put', 1, 1], ['put', 2, 2], ['get', 1], ['get', 2]], 2", "expected": "[None, None, 1, 2]"},
        ],
        "hints": [
            "Use an OrderedDict (Python) which maintains insertion order and supports move_to_end.",
            "On 'get': move the key to the end (most recently used). On 'put': if at capacity, remove the first item.",
            "For 'put' of an existing key: update value and move to end.",
        ],
        "solution": {
            "python": _py(
                "from collections import OrderedDict\n"
                "\n"
                "def lru_cache(operations: list, capacity: int) -> list:\n"
                "    cache = OrderedDict()\n"
                "    results = []\n"
                "    for op in operations:\n"
                "        if op[0] == 'put':\n"
                "            _, key, value = op\n"
                "            if key in cache:\n"
                "                cache.move_to_end(key)\n"
                "            cache[key] = value\n"
                "            if len(cache) > capacity:\n"
                "                cache.popitem(last=False)\n"
                "            results.append(None)\n"
                "        elif op[0] == 'get':\n"
                "            _, key = op\n"
                "            if key in cache:\n"
                "                cache.move_to_end(key)\n"
                "                results.append(cache[key])\n"
                "            else:\n"
                "                results.append(-1)\n"
                "    return results"
            ),
        },
    },
    {
        "title": "Minimum Stack",
        "difficulty": "medium",
        "category": "Advanced",
        "description": (
            "Design a stack that supports push, pop, top, and retrieving the minimum element in constant time.\n\n"
            "Implement `min_stack_operations(operations)` where operations is a list of tuples:\n"
            "- ['push', x]: Push element x\n"
            "- ['pop']: Remove top element\n"
            "- ['top']: Get top element\n"
            "- ['getMin']: Get minimum element\n\n"
            "**Example:**\n```\nInput: [['push', -2], ['push', 0], ['push', -3], ['getMin'], ['pop'], ['top'], ['getMin']]\nOutput: [None, None, None, -3, None, 0, -2]\n```"
        ),
        "starter_code": {
            "python": _py("def min_stack_operations(operations: list) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function minStackOperations(operations) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc minStackOperations(operations [][]interface{}) []interface{} {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn min_stack_operations(operations: Vec<Vec<i32>>) -> Vec<Option<i32>> {\n    // Your code here\n    vec![]\n}"),
        },
        "test_cases": [
            {"input": "[['push', -2], ['push', 0], ['push', -3], ['getMin'], ['pop'], ['top'], ['getMin']]", "expected": "[None, None, None, -3, None, 0, -2]"},
            {"input": "[['push', 1], ['getMin'], ['push', 2], ['getMin']]", "expected": "[None, 1, None, 1]"},
        ],
        "hints": [
            "Use two stacks: one for values, one for minimums.",
            "When pushing, also push the current minimum onto the min stack.",
            "When popping, pop from both stacks.",
        ],
        "solution": {
            "python": _py(
                "def min_stack_operations(operations: list) -> list:\n"
                "    stack = []\n"
                "    min_stack = []\n"
                "    results = []\n"
                "    for op in operations:\n"
                "        if op[0] == 'push':\n"
                "            val = op[1]\n"
                "            stack.append(val)\n"
                "            if not min_stack or val <= min_stack[-1]:\n"
                "                min_stack.append(val)\n"
                "            else:\n"
                "                min_stack.append(min_stack[-1])\n"
                "            results.append(None)\n"
                "        elif op[0] == 'pop':\n"
                "            stack.pop()\n"
                "            min_stack.pop()\n"
                "            results.append(None)\n"
                "        elif op[0] == 'top':\n"
                "            results.append(stack[-1])\n"
                "        elif op[0] == 'getMin':\n"
                "            results.append(min_stack[-1])\n"
                "    return results"
            ),
        },
    },
    {
        "title": "Product of Array Except Self",
        "difficulty": "medium",
        "category": "Advanced",
        "description": (
            "Given an integer list `nums`, return a list where `output[i]` is the product of all elements of "
            "`nums` except `nums[i]`. Do not use division.\n\n"
            "**Example:**\n```\nInput: [1, 2, 3, 4]\nOutput: [24, 12, 8, 6]\n```"
        ),
        "starter_code": {
            "python": _py("def product_except_self(nums: list) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function productExceptSelf(nums) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc productExceptSelf(nums []int) []int {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn product_except_self(nums: Vec<i32>) -> Vec<i32> {\n    // Your code here\n    vec![]\n}"),
        },
        "test_cases": [
            {"input": "[1, 2, 3, 4]", "expected": "[24, 12, 8, 6]"},
            {"input": "[-1, 1, 0, -3, 3]", "expected": "[0, 0, 9, 0, 0]"},
            {"input": "[1, 1]", "expected": "[1, 1]"},
        ],
        "hints": [
            "Compute prefix products (product of all elements to the left) and suffix products (to the right).",
            "output[i] = prefix[i] * suffix[i].",
            "You can compute the result in O(1) extra space by using the output array for prefix products.",
        ],
        "solution": {
            "python": _py(
                "def product_except_self(nums: list) -> list:\n"
                "    n = len(nums)\n"
                "    result = [1] * n\n"
                "    prefix = 1\n"
                "    for i in range(n):\n"
                "        result[i] = prefix\n"
                "        prefix *= nums[i]\n"
                "    suffix = 1\n"
                "    for i in range(n - 1, -1, -1):\n"
                "        result[i] *= suffix\n"
                "        suffix *= nums[i]\n"
                "    return result"
            ),
        },
    },
    {
        "title": "Find Median from Data Stream",
        "difficulty": "hard",
        "category": "Advanced",
        "description": (
            "Given a list of numbers, implement a function that finds the median after each insertion.\n\n"
            "Return a list of medians after each number is added.\n\n"
            "**Example:**\n```\nInput: [5, 15, 1, 3]\nOutput: [5, 10, 5, 4]\nExplanation:\n- After 5: median = 5\n- After 5,15: median = (5+15)/2 = 10\n- After 5,15,1: sorted=[1,5,15], median = 5\n- After 5,15,1,3: sorted=[1,3,5,15], median = (3+5)/2 = 4\n```"
        ),
        "starter_code": {
            "python": _py("def find_median_stream(nums: list) -> list:\n    # Your code here\n    pass"),
            "javascript": _js("function findMedianStream(nums) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc findMedianStream(nums []int) []float64 {\n    // Your code here\n    return nil\n}"),
            "rust": _rs("pub fn find_median_stream(nums: Vec<i32>) -> Vec<f64> {\n    // Your code here\n    vec![]\n}"),
        },
        "test_cases": [
            {"input": "[5, 15, 1, 3]", "expected": "[5, 10.0, 5, 4.0]"},
            {"input": "[1, 2]", "expected": "[1, 1.5]"},
            {"input": "[1]", "expected": "[1]"},
        ],
        "hints": [
            "Maintain a sorted list. After each insertion, find the median.",
            "For an odd number of elements, the median is the middle element.",
            "For an even number, it's the average of the two middle elements.",
        ],
        "solution": {
            "python": _py(
                "import bisect\n"
                "\n"
                "def find_median_stream(nums: list) -> list:\n"
                "    sorted_list = []\n"
                "    medians = []\n"
                "    for num in nums:\n"
                "        bisect.insort(sorted_list, num)\n"
                "        n = len(sorted_list)\n"
                "        if n % 2 == 1:\n"
                "            medians.append(sorted_list[n // 2])\n"
                "        else:\n"
                "            medians.append((sorted_list[n // 2 - 1] + sorted_list[n // 2]) / 2)\n"
                "    return medians"
            ),
        },
    },
    {
        "title": "Word Break",
        "difficulty": "medium",
        "category": "Advanced",
        "description": (
            "Given a string `s` and a list of strings `word_dict`, determine if `s` can be segmented into a "
            "space-separated sequence of one or more dictionary words.\n\n"
            "**Example:**\n```\nInput: 'leetcode', ['leet', 'code']\nOutput: True\n\nInput: 'applepenapple', ['apple', 'pen']\nOutput: True\n```"
        ),
        "starter_code": {
            "python": _py("def word_break(s: str, word_dict: list) -> bool:\n    # Your code here\n    pass"),
            "javascript": _js("function wordBreak(s, wordDict) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc wordBreak(s string, wordDict []string) bool {\n    // Your code here\n    return false\n}"),
            "rust": _rs("pub fn word_break(s: &str, word_dict: Vec<&str>) -> bool {\n    // Your code here\n    false\n}"),
        },
        "test_cases": [
            {"input": "leetcode, ['leet', 'code']", "expected": "True"},
            {"input": "applepenapple, ['apple', 'pen']", "expected": "True"},
            {"input": "catsandog, ['cats', 'dog', 'sand', 'and', 'cat']", "expected": "False"},
        ],
        "hints": [
            "Use dynamic programming: dp[i] = True if s[:i] can be segmented.",
            "For each position i, check if there's a word in the dictionary that ends at i and dp[start] is True.",
            "Convert word_dict to a set for O(1) lookups.",
        ],
        "solution": {
            "python": _py(
                "def word_break(s: str, word_dict: list) -> bool:\n"
                "    word_set = set(word_dict)\n"
                "    n = len(s)\n"
                "    dp = [False] * (n + 1)\n"
                "    dp[0] = True\n"
                "    for i in range(1, n + 1):\n"
                "        for j in range(i):\n"
                "            if dp[j] and s[j:i] in word_set:\n"
                "                dp[i] = True\n"
                "                break\n"
                "    return dp[n]"
            ),
        },
    },
    # ===================================================================
    # BONUS CHALLENGES (5 extra)
    # ===================================================================
    {
        "title": "Contains Duplicate",
        "difficulty": "easy",
        "category": "Arrays & Strings",
        "description": (
            "Given a list of integers `nums`, return True if any value appears at least twice in the list. "
            "Return False if every element is distinct.\n\n"
            "**Example:**\n```\nInput: [1, 2, 3, 1]\nOutput: True\n\nInput: [1, 2, 3, 4]\nOutput: False\n```"
        ),
        "starter_code": {
            "python": _py("def contains_duplicate(nums: list) -> bool:\n    # Your code here\n    pass"),
            "javascript": _js("function containsDuplicate(nums) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc containsDuplicate(nums []int) bool {\n    // Your code here\n    return false\n}"),
            "rust": _rs("pub fn contains_duplicate(nums: Vec<i32>) -> bool {\n    // Your code here\n    false\n}"),
        },
        "test_cases": [
            {"input": "[1, 2, 3, 1]", "expected": "True"},
            {"input": "[1, 2, 3, 4]", "expected": "False"},
            {"input": "[1, 1, 1, 1]", "expected": "True"},
            {"input": "[]", "expected": "False"},
        ],
        "hints": [
            "Use a set to track seen numbers.",
            "Compare the length of the list with the length of a set created from it.",
            "If len(set(nums)) != len(nums), there are duplicates.",
        ],
        "solution": {
            "python": _py(
                "def contains_duplicate(nums: list) -> bool:\n"
                "    return len(nums) != len(set(nums))"
            ),
        },
    },
    {
        "title": "Missing Number",
        "difficulty": "easy",
        "category": "Arrays & Strings",
        "description": (
            "Given a list `nums` containing n distinct numbers in the range [0, n], return the only number "
            "in the range that is missing from the list.\n\n"
            "**Example:**\n```\nInput: [3, 0, 1]\nOutput: 2\n\nInput: [0, 1]\nOutput: 2\n```"
        ),
        "starter_code": {
            "python": _py("def missing_number(nums: list) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function missingNumber(nums) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc missingNumber(nums []int) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn missing_number(nums: Vec<i32>) -> i32 {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "[3, 0, 1]", "expected": "2"},
            {"input": "[0, 1]", "expected": "2"},
            {"input": "[9, 6, 4, 2, 3, 5, 7, 0, 1]", "expected": "8"},
        ],
        "hints": [
            "The sum of 0 to n is n*(n+1)/2. Subtract the actual sum to find the missing number.",
            "Alternatively, use XOR: XOR all indices and all values, the result is the missing number.",
            "The mathematical approach is simplest: expected_sum - actual_sum.",
        ],
        "solution": {
            "python": _py(
                "def missing_number(nums: list) -> int:\n"
                "    n = len(nums)\n"
                "    expected_sum = n * (n + 1) // 2\n"
                "    actual_sum = sum(nums)\n"
                "    return expected_sum - actual_sum"
            ),
        },
    },
    {
        "title": "Count Primes",
        "difficulty": "medium",
        "category": "Math",
        "description": (
            "Given an integer `n`, return the number of prime numbers that are strictly less than `n`.\n\n"
            "**Example:**\n```\nInput: 10\nOutput: 4\nExplanation: Primes less than 10 are 2, 3, 5, 7.\n```"
        ),
        "starter_code": {
            "python": _py("def count_primes(n: int) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function countPrimes(n) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc countPrimes(n int) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn count_primes(n: usize) -> usize {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "10", "expected": "4"},
            {"input": "0", "expected": "0"},
            {"input": "1", "expected": "0"},
            {"input": "100", "expected": "25"},
        ],
        "hints": [
            "Use the Sieve of Eratosthenes: create a boolean array and mark composites.",
            "Start from 2, mark all multiples of each prime as composite.",
            "The sieve runs in O(n log log n) time.",
        ],
        "solution": {
            "python": _py(
                "def count_primes(n: int) -> int:\n"
                "    if n < 2:\n"
                "        return 0\n"
                "    is_prime = [True] * n\n"
                "    is_prime[0] = is_prime[1] = False\n"
                "    for i in range(2, int(n**0.5) + 1):\n"
                "        if is_prime[i]:\n"
                "            for j in range(i*i, n, i):\n"
                "                is_prime[j] = False\n"
                "    return sum(is_prime)"
            ),
        },
    },
    {
        "title": "Valid Anagram",
        "difficulty": "easy",
        "category": "Arrays & Strings",
        "description": (
            "Given two strings `s` and `t`, return True if `t` is an anagram of `s`, and False otherwise.\n\n"
            "**Example:**\n```\nInput: 'anagram', 'nagaram'\nOutput: True\n\nInput: 'rat', 'car'\nOutput: False\n```"
        ),
        "starter_code": {
            "python": _py("def is_anagram(s: str, t: str) -> bool:\n    # Your code here\n    pass"),
            "javascript": _js("function isAnagram(s, t) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc isAnagram(s, t string) bool {\n    // Your code here\n    return false\n}"),
            "rust": _rs("pub fn is_anagram(s: &str, t: &str) -> bool {\n    // Your code here\n    false\n}"),
        },
        "test_cases": [
            {"input": "anagram, nagaram", "expected": "True"},
            {"input": "rat, car", "expected": "False"},
            {"input": "listen, silent", "expected": "True"},
            {"input": "a, ab", "expected": "False"},
        ],
        "hints": [
            "Two strings are anagrams if they have the same characters with the same counts.",
            "Sort both strings and compare them.",
            "Or use a frequency counter (dictionary/Counter).",
        ],
        "solution": {
            "python": _py(
                "def is_anagram(s: str, t: str) -> bool:\n"
                "    return sorted(s) == sorted(t)"
            ),
        },
    },
    {
        "title": "Best Time to Buy and Sell Stock",
        "difficulty": "easy",
        "category": "Dynamic Programming",
        "description": (
            "Given a list `prices` where `prices[i]` is the price of a stock on day i, return the maximum "
            "profit you can achieve from a single buy and sell transaction. You must buy before you sell.\n\n"
            "**Example:**\n```\nInput: [7, 1, 5, 3, 6, 4]\nOutput: 5\nExplanation: Buy on day 2 (price=1), sell on day 5 (price=6), profit = 5.\n```"
        ),
        "starter_code": {
            "python": _py("def max_profit(prices: list) -> int:\n    # Your code here\n    pass"),
            "javascript": _js("function maxProfit(prices) {\n    // Your code here\n}"),
            "go": _go("package main\n\nfunc maxProfit(prices []int) int {\n    // Your code here\n    return 0\n}"),
            "rust": _rs("pub fn max_profit(prices: Vec<i32>) -> i32 {\n    // Your code here\n    0\n}"),
        },
        "test_cases": [
            {"input": "[7, 1, 5, 3, 6, 4]", "expected": "5"},
            {"input": "[7, 6, 4, 3, 1]", "expected": "0"},
            {"input": "[2, 4, 1]", "expected": "2"},
        ],
        "hints": [
            "Track the minimum price seen so far and the maximum profit.",
            "For each price, calculate profit = price - min_price and update max_profit.",
            "This is a one-pass O(n) solution.",
        ],
        "solution": {
            "python": _py(
                "def max_profit(prices: list) -> int:\n"
                "    if not prices:\n"
                "        return 0\n"
                "    min_price = prices[0]\n"
                "    max_profit = 0\n"
                "    for price in prices[1:]:\n"
                "        max_profit = max(max_profit, price - min_price)\n"
                "        min_price = min(min_price, price)\n"
                "    return max_profit"
            ),
        },
    },
]
