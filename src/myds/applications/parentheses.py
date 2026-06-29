"""괄호 짝 맞추기 — 스택의 LIFO 성질을 활용한 응용.

여는 괄호를 스택에 쌓고, 닫는 괄호를 만나면 가장 최근에 연 것과
짝이 맞는지 비교한다. 교차된 괄호를 잡으려면 LIFO가 필수다.
"""
from myds import Stack


def is_balanced(s):
    """문자열 s의 괄호가 올바르게 짝지어졌으면 True, 아니면 False."""
    stack = Stack()
    pairs = {")": "(", "}": "{", "]": "["}
    for char in s:
        if char in "({[":
            stack.push(char)
        elif char in ")}]":
            if stack.is_empty():
                return False
            if stack.pop() != pairs[char]:
                return False
    return stack.is_empty()