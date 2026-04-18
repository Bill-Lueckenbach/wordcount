import pytest
from wordcount.wordcount import get_word_to_count, print_words, print_top


def test_get_word_to_count(tmp_path):
    """Test that get_word_to_count correctly counts words in a file."""
    # Arrange
    # Create a temporary file path within the pytest temp directory
    test_file = tmp_path / "test.txt"
    # Define test content with repeated words to verify counting logic
    test_content = "Hello world hello Python python programming"
    # Write the test content to the temporary file
    test_file.write_text(test_content)

    # Act
    result = get_word_to_count(str(test_file))

    # Assert
    expected = {
        "hello": 2,
        "world": 1,
        "python": 2,
        "programming": 1
    }
    assert result == expected, (
        f"Testing: Word count from file\n"
        f"Expected: {expected}\n"
        f"Received: {result}"
    )


def test_get_word_to_count_empty_file(tmp_path):
    """Test get_word_to_count with an empty file."""
    # Arrange
    # Create a temporary file path for an empty file test
    test_file = tmp_path / "empty.txt"
    # Write empty content to create the file
    test_file.write_text("")

    # Act
    result = get_word_to_count(str(test_file))

    # Assert
    assert result == {}, (
        f"Testing: Empty file returns empty dictionary\n"
        f"Expected: {{}}\n"
        f"Received: {result}"
    )


def test_get_word_to_count_case_insensitive(tmp_path):
    """Test that get_word_to_count treats words case-insensitively."""
    # Arrange
    # Create a temporary file path for case sensitivity test
    test_file = tmp_path / "case_test.txt"
    # Define content with mixed case versions of the same word
    test_content = "The THE the"
    # Write the mixed case content to the temporary file
    test_file.write_text(test_content)

    # Act
    result = get_word_to_count(str(test_file))

    # Assert
    expected = {"the": 3}
    assert result == expected, (
        f"Testing: Case insensitivity\n"
        f"Expected: {expected}\n"
        f"Received: {result}"
    )


def test_get_word_to_count_punctuation(tmp_path):
    """Test that get_word_to_count handles punctuation correctly."""
    # Arrange
    # Create a temporary file path for punctuation test
    test_file = tmp_path / "punct_test.txt"
    # Define content with punctuation attached to words
    test_content = "hello, world! hello."
    # Write the content with punctuation to the temporary file
    test_file.write_text(test_content)

    # Act
    result = get_word_to_count(str(test_file))

    # Assert
    # split() treats punctuation as separate words
    expected = {
        "hello,": 1,
        "world!": 1,
        "hello.": 1
    }
    assert result == expected, (
        f"Testing: Punctuation handling\n"
        f"Expected: {expected}\n"
        f"Received: {result}"
    )


def test_print_words_basic(capsys):
    """Test that print_words prints words in sorted order with counts."""
    # Arrange
    # Create a dictionary with multiple words and their counts
    word_to_count = {
        "python": 3,
        "hello": 2,
        "world": 1,
        "apple": 1
    }

    # Act
    # Call print_words function
    print_words(word_to_count)

    # Assert
    # Capture the printed output
    captured = capsys.readouterr()
    # Verify the output is sorted alphabetically and formatted correctly
    expected_output = "apple 1\nhello 2\npython 3\nworld 1\n"
    assert captured.out == expected_output, (
        f"Testing: print_words basic output\n"
        f"Expected: {repr(expected_output)}\n"
        f"Received: {repr(captured.out)}"
    )


def test_print_words_empty_dict(capsys):
    """Test that print_words handles an empty dictionary."""
    # Arrange
    # Create an empty dictionary
    word_to_count = {}

    # Act
    # Call print_words function
    print_words(word_to_count)

    # Assert
    # Capture the printed output
    captured = capsys.readouterr()
    # Verify no output is produced for empty dictionary
    assert captured.out == "", (
        f"Testing: print_words with empty dictionary\n"
        f"Expected: '' (empty string)\n"
        f"Received: {repr(captured.out)}"
    )


def test_print_words_single_word(capsys):
    """Test that print_words works with a single word."""
    # Arrange
    # Create a dictionary with a single word
    word_to_count = {"hello": 5}

    # Act
    # Call print_words function
    print_words(word_to_count)

    # Assert
    # Capture the printed output
    captured = capsys.readouterr()
    # Verify the single word is printed correctly
    assert captured.out == "hello 5\n", (
        f"Testing: print_words with single word\n"
        f"Expected: 'hello 5\\n'\n"
        f"Received: {repr(captured.out)}"
    )


def test_print_words_sorted_order(capsys):
    """Test that print_words sorts words alphabetically."""
    # Arrange
    # Create a dictionary with words in non-alphabetical order
    word_to_count = {
        "zebra": 2,
        "apple": 1,
        "mango": 3,
        "banana": 1
    }

    # Act
    # Call print_words function
    print_words(word_to_count)

    # Assert
    # Capture the printed output
    captured = capsys.readouterr()
    # Verify words are sorted alphabetically regardless of insertion order
    expected_output = "apple 1\nbanana 1\nmango 3\nzebra 2\n"
    assert captured.out == expected_output, (
        f"Testing: print_words alphabetical order\n"
        f"Expected: {repr(expected_output)}\n"
        f"Received: {repr(captured.out)}"
    )


def test_print_top_basic(capsys):
    """Test that print_top prints top words by count in descending order."""
    # Arrange
    # Create a dictionary with multiple words and their counts
    word_to_count = {
        "python": 5,
        "hello": 3,
        "world": 2,
        "apple": 1
    }

    # Act
    # Call print_top function
    print_top(word_to_count)

    # Assert
    # Capture the printed output
    captured = capsys.readouterr()
    # Verify output is sorted by count descending (highest count first)
    expected_output = "python 5\nhello 3\nworld 2\napple 1\n"
    assert captured.out == expected_output, (
        f"Testing: print_top basic output\n"
        f"Expected: {repr(expected_output)}\n"
        f"Received: {repr(captured.out)}"
    )


def test_print_top_empty_dict(capsys):
    """Test that print_top handles an empty dictionary."""
    # Arrange
    # Create an empty dictionary
    word_to_count = {}

    # Act
    # Call print_top function
    print_top(word_to_count)

    # Assert
    # Capture the printed output
    captured = capsys.readouterr()
    # Verify no output is produced for empty dictionary
    assert captured.out == "", (
        f"Testing: print_top with empty dictionary\n"
        f"Expected: '' (empty string)\n"
        f"Received: {repr(captured.out)}"
    )


def test_print_top_single_word(capsys):
    """Test that print_top works with a single word."""
    # Arrange
    # Create a dictionary with a single word
    word_to_count = {"hello": 10}

    # Act
    # Call print_top function
    print_top(word_to_count)

    # Assert
    # Capture the printed output
    captured = capsys.readouterr()
    # Verify the single word is printed correctly
    assert captured.out == "hello 10\n", (
        f"Testing: print_top with single word\n"
        f"Expected: 'hello 10\\n'\n"
        f"Received: {repr(captured.out)}"
    )


def test_print_top_limit_twenty(capsys):
    """Test that print_top limits output to top 20 words."""
    # Arrange
    # Create a dictionary with 30 words
    word_to_count = {}
    for i in range(30):
        word_to_count[f"word{i}"] = 30 - i  # Counts from 30 to 1

    # Act
    # Call print_top function
    print_top(word_to_count)

    # Assert
    # Capture the printed output
    captured = capsys.readouterr()
    lines = captured.out.strip().split("\n")
    # Verify only 20 lines are printed
    assert len(lines) == 20, (
        f"Testing: print_top limits to 20 words\n"
        f"Expected: 20 lines\n"
        f"Received: {len(lines)} lines"
    )
    # Verify the first line has the highest count (30)
    assert lines[0].startswith("word0 30"), (
        f"Testing: print_top first line has highest count\n"
        f"Expected: Line starting with 'word0 30'\n"
        f"Received: {lines[0]}"
    )
    # Verify the last line has count 11 (top 20, so counts 30 down to 11)
    assert "11" in lines[-1], (
        f"Testing: print_top last line has count 11\n"
        f"Expected: Line containing '11'\n"
        f"Received: {lines[-1]}"
    )


def test_print_top_descending_order(capsys):
    """Test that print_top sorts by count in descending order."""
    # Arrange
    # Create a dictionary with words in random count order
    word_to_count = {
        "apple": 1,
        "zebra": 5,
        "banana": 3,
        "mango": 4,
        "hello": 2
    }

    # Act
    # Call print_top function
    print_top(word_to_count)

    # Assert
    # Capture the printed output
    captured = capsys.readouterr()
    # Verify output is sorted by count descending
    expected_output = "zebra 5\nmango 4\nbanana 3\nhello 2\napple 1\n"
    assert captured.out == expected_output, (
        f"Testing: print_top descending order by count\n"
        f"Expected: {repr(expected_output)}\n"
        f"Received: {repr(captured.out)}"
    )
