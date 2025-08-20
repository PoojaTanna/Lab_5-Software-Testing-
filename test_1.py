from math_utils import is_even

def test_is_even_true():
    assert is_even(2) == True
    assert is_even(10) == True
    assert is_even(0) == True   # edge case

def test_is_even_false():
    assert is_even(3) == False
    assert is_even(11) == False
    assert is_even(-5) == False
