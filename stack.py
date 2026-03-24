"""
Name: Bramesh Patel
Date: 03/24/2026
File: stack.py
Description:
This file implements a Stack ADT using a Python list.
Only stack operations are exposed (Adapter Pattern).
"""


class Stack:
    def __init__(self):
        # Internal list to store stack elements
        self._data = []

    def push(self, item):
        # Adds an item to the top of the stack
        # Example: [1,2] -> push(3) -> [1,2,3]
        self._data.append(item)

    def pop(self):
        # Removes and returns the top element
        # Important: Last element is removed (LIFO behavior)
        if self.is_empty():
            raise Exception("Stack is empty")
        return self._data.pop()

    def peek(self):
        # Returns the top element WITHOUT removing it
        if self.is_empty():
            raise Exception("Stack is empty")
        return self._data[-1]

    def is_empty(self):
        # Checks if stack has no elements
        return len(self._data) == 0

    def size(self):
        # Returns number of elements in stack
        return len(self._data)