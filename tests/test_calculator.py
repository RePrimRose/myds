from myds.applications.calculator import calculate, infix_to_postfix


def test_precedence():
    assert calculate(["3", "+", "4", "*", "2"]) == 11.0    # 곱셈 먼저
    assert calculate(["(", "3", "+", "4", ")", "*", "2"]) == 14.0  # 괄호 우선


def test_left_associativity():
    assert calculate(["10", "-", "2", "-", "3"]) == 5.0    # (10-2)-3


def test_infix_to_postfix_conversion():
    assert infix_to_postfix(["3", "+", "4", "*", "2"]) == ["3", "4", "2", "*", "+"]