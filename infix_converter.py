"""
Name: Bramesh Patel
Date: 03/24/2026
File: infix_converter.py
Description:
Converts infix expressions into postfix using stack.
"""

from stack import Stack


class InfixToPostfixConverter:

    def __init__(self):
        # Define operator precedence
        self.precedence = {'+': 1, '-': 1, '*': 2, '/': 2}

    def convert(self, expression):

        stack = Stack()   # stack to hold operators
        output = []       # final postfix result

        tokens = expression.split()

        # Go through each token one by one
        for token in tokens:

            # CASE 1: Operand → directly add to output
            if token.isalnum():
                output.append(token)

            # CASE 2: Left parenthesis → push to stack
            elif token == '(':
                stack.push(token)

            # CASE 3: Right parenthesis → pop until '('
            elif token == ')':
                while not stack.is_empty() and stack.peek() != '(':
                    output.append(stack.pop())
                stack.pop()  # remove '('

            # CASE 4: Operator
            else:
                # While stack has operator with higher or equal precedence
                while (not stack.is_empty() and
                       stack.peek() != '(' and
                       self.precedence[token] <= self.precedence.get(stack.peek(), 0)):
                    output.append(stack.pop())

                # Push current operator
                stack.push(token)

        # After loop → pop remaining operators
        while not stack.is_empty():
            output.append(stack.pop())

        return " ".join(output)