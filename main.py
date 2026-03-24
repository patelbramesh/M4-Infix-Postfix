"""
Name: Bramesh Patel
Date: 03/24/2026
File: main.py
Description:
Main driver file to test postfix evaluator and infix converter.
"""

from postfix_evaluator import PostfixEvaluator
from infix_converter import InfixToPostfixConverter


def test_postfix():
    # Create evaluator object
    evaluator = PostfixEvaluator()

    # Test data from assignment
    postfix_list = [
        "5 3 +",
        "8 2 - 3 +",
        "5 3 8 * +",
        "6 2 / 3 +",
        "5 8 + 3 -",
        "5 3 + 8 *",
        "8 2 3 * + 6 -",
        "5 3 8 * + 2 /",
        "8 2 + 3 6 * -",
        "5 3 + 8 2 / -"
    ]

    print("----- Postfix Evaluator -----")

    # Loop through each expression
    for exp in postfix_list:
        result = evaluator.evaluate(exp)
        print(f"[{exp}] = {result}")


def test_infix():
    # Create converter object
    converter = InfixToPostfixConverter()

    infix_list = [
        "A + B",
        "A + B * C",
        "( A + B ) * C",
        "A * B + C / D",
        "( A + B ) * ( C - D )",
        "A + B * C - D / E",
        "A * ( B + C ) / D",
        "( A + B * C ) / ( D - E )",
        "A + ( B - C ) * D",
        "( A + B * ( C - D ) ) / E"
    ]

    print("\n----- Infix to Postfix Converter -----")

    # Loop through each expression
    for exp in infix_list:
        result = converter.convert(exp)
        print(f"[{exp}] -> [{result}]")


# Program starts here
if __name__ == "__main__":
    test_postfix()
    test_infix()