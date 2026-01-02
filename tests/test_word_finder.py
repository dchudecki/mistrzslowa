def test_find_longest_word():
    from src.word_finder import find_longest_word

    # Sample dictionary for testing
    sample_dictionary = ["cat", "bat", "rat", "cart", "track", "tack", "act", "at", "ratchet"]
    
    # Test case 1: Normal case
    letters = "track"
    expected = "track"
    result = find_longest_word(letters, sample_dictionary)
    assert result == expected, f"Expected {expected}, but got {result}"

    # Test case 2: No valid words
    letters = "xyzabc"
    expected = ""
    result = find_longest_word(letters, sample_dictionary)
    assert result == expected, f"Expected {expected}, but got {result}"

    # Test case 3: Multiple longest words
    letters = "catt"
    expected = "cat"
    result = find_longest_word(letters, sample_dictionary)
    assert result == expected, f"Expected {expected}, but got {result}"

    # Test case 4: All letters used
    letters = "ratchet"
    expected = "ratchet"
    result = find_longest_word(letters, sample_dictionary)
    assert result == expected, f"Expected {expected}, but got {result}"

    # Test case 5: Edge case with empty input
    letters = ""
    expected = ""
    result = find_longest_word(letters, sample_dictionary)
    assert result == expected, f"Expected {expected}, but got {result}"