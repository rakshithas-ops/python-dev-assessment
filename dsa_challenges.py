def filter_and_sort_evens(numbers):
    """
    Returns a sorted list containing only the even numbers from the input list.
    """
    return sorted([num for num in numbers if num % 2 == 0])


def count_character_frequency(text):
    """
    Returns a dictionary of character frequencies (case-insensitive).
    """
    frequency = {}
    for char in text.lower():
        frequency[char] = frequency.get(char, 0) + 1
    return frequency


# Example calls
numbers = [7, 2, 9, 4, 6, 1, 8, 3, 10, 5]
print(filter_and_sort_evens(numbers))
# Output: [2, 4, 6, 8, 10]

text = "Hello World!"
print(count_character_frequency(text))
# Output: {'h': 1, 'e': 1, 'l': 3, 'o': 2, ' ': 1, 'w': 1, 'r': 1, 'd': 1, '!': 1}