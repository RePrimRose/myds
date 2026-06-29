"""수식 계산기 — 스택을 활용한 응용.

infix_to_postfix: 중위 표기(3+4*2)를 후위 표기(3 4 2 * +)로 변환.
                  연산자를 스택에 잠시 보관하며 우선순위에 따라 방출(션팅 야드).
eval_postfix:     후위 표기를 스택으로 계산. 숫자는 push, 연산자는 둘을 꺼내 계산.
"""
from myds import Stack


def infix_to_postfix(tokens):
    output = []          # 후위 표기 결과 (리스트)
    stack = Stack()      # 연산자 임시 보관 (옆 선로)
    prec = {"+": 1, "-": 1, "*": 2, "/": 2}   # 우선순위

    for token in tokens:
        if token not in prec and token not in ("(", ")"):
            # 숫자: 바로 출력
            output.append(token)
        elif token in prec:
            # 연산자: 스택 위가 더 높거나 같은 우선순위인 동안 꺼낸다
            # 조건: 스택이 안 비었고 AND 맨 위가 '(' 가 아니고
            #       AND 맨 위 연산자의 우선순위 >= 지금 연산자
            while (not stack.is_empty()
                   and stack.peek() != "("
                   and prec[stack.peek()] >= prec[token]):
                output.append(stack.pop())      # 꺼내서 출력으로
            stack.push(token)
        elif token == "(":
            # 여는 괄호: 무조건 push
            stack.push(token)
        elif token == ")":
            # 닫는 괄호: '(' 만날 때까지 꺼내서 출력
            while not stack.is_empty() and stack.peek() != "(":
                output.append(stack.pop())
            stack.pop()   # '(' 를 꺼내서 버림
    
    # 남은 연산자 전부 출력으로
    while not stack.is_empty():
        output.append(stack.pop())

    return output


def eval_postfix(tokens):
    stack = Stack()
    operators = {"+", "-", "*", "/"}

    for token in tokens:
        if token not in operators:
            # 숫자: 스택에 push (문자열이니 숫자로 변환해서)
            stack.push(float(token))
        else:
            # 연산자: 두 개를 꺼낸다
            # 주의! 꺼내는 순서와 피연산자 순서
            right = stack.pop()   # 먼저 꺼낸 게 오른쪽? 왼쪽?
            left = stack.pop()    # 나중에 꺼낸 게?
            if token == "+":
                result = left + right
            elif token == "-":
                result = left - right
            elif token == "*":
                result = left * right
            elif token == "/":
                result = left / right
            # 계산 결과를 다시 push
            stack.push(result)
    return stack.pop()


def calculate(tokens):
    """중위 표기를 받아 변환 후 계산까지 한 번에. 두 함수를 잇는 편의 함수."""
    return eval_postfix(infix_to_postfix(tokens))