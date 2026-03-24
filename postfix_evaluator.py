"""
Name: Bramesh Patel
Date: 03/24/2026
File: postfix_evaluator.py
Description:
Evaluates postfix expressions using a stack.
"""

from stack import Stack


class PostfixEvaluator:

    def evaluate(self, expression):
        # Create a stack to store operands
        stack = Stack()

        # Split expression into tokens (ex: "5 3 +" → ["5","3","+"])
        tokens = expression.split()

        # Loop through each token
        for token in tokens:

            # CASE 1: If token is a number → push to stack
            if token.isdigit():
                stack.push(int(token))

            # CASE 2: If token is an operator
            else:
                # Pop TWO values (IMPORTANT ORDER)
                right = stack.pop()   # second operand
                left = stack.pop()    # first operand

                # Perform operation
                if token == '+':
                    result = left + right
                elif token == '-':
                    result = left - right
                elif token == '*':
                    result = left * right
                elif token == '/':
                    result = left / right

                # Push result back into stack
                stack.push(result)

        # Final result remains in stack
        return stack.pop()