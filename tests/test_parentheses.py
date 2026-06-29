from myds.applications.parentheses import is_balanced


def test_balanced_cases():
    assert is_balanced("({[]})") is True
    assert is_balanced("{[()]}") is True
    assert is_balanced("") is True
    assert is_balanced("a(b)c") is True


def test_unbalanced_cases():
    assert is_balanced("([)]") is False    # 교차
    assert is_balanced("(()") is False     # 안 닫힘
    assert is_balanced("())") is False     # 안 열림
    assert is_balanced(")(") is False      # 순서 뒤바뀜