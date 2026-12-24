from main import add

def test_add():
    assert add(4,5) == 9
    assert add(1,2) == 3
    assert add(4,-6) == -2
    assert add(5,5) == 10