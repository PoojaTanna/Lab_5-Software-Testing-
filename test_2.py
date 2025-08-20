from string_utils import reverse_string

def test_reverse_string_basic():
    assert reverse_string("hello") == "olleh"
    assert reverse_string("Python") == "nohtyP"

def test_reverse_string_edge_cases():
    assert reverse_string("") == ""        # empty string
    assert reverse_string("a") == "a"      # single char
    assert reverse_string("madam") == "madam"  # palindrome
