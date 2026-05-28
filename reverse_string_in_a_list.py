# Print heading
print("Reversed string in the list")


# Function to reverse each string inside a list
def reverse_string(word):

    # Use list comprehension to reverse every string
    # [::-1] reverses a string
    return [char[::-1] for char in word]


# List of words
new_list = ["obel", "lebo", "karabo", "karabo"]

# Print reversed words
print(reverse_string(new_list))