def reverse_string(s):
    """
    Function to reverse a string.
    
    Args:
        s (str): The string to reverse
        
    Returns:
        str: The reversed string
    """
    return s[::-1]


# Example usage
if __name__ == "__main__":
    # Test with different strings
    text1 = "Hello"
    text2 = "Python"
    text3 = "Welcome to IVC"
    
    print(f"Original: {text1}")
    print(f"Reversed: {reverse_string(text1)}")
    print()
    
    print(f"Original: {text2}")
    print(f"Reversed: {reverse_string(text2)}")
    print()
    
    print(f"Original: {text3}")
    print(f"Reversed: {reverse_string(text3)}")
