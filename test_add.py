from add import addition3

def test_addition3():
    assert addition3(1, 2, 3) == 6
    assert addition3(0, 0, 0) == 0
    assert addition3(-3, -3, -10) == -16