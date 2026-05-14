# Example usage with loop
if __name__ == "__main__":
    # Test with different strings
    strings = ["Hello", "Python", "Welcome to IVC"]
    
    for text in strings:
        reversed_text = ""
        # Loop through the string in reverse order
        for i in range(len(text) - 1, -1, -1):
            reversed_text += text[i]
        
        print(f"Original: {text}")
        print(f"Reversed: {reversed_text}")
        print()
