from strmodule import concatenate, get_length, convert_to_upper, convert_to_lower

result1 = concatenate("Hello, ", "world!")
result2 = get_length("Python")
result3 = convert_to_upper("hello")
result4 = convert_to_lower("WORLD")

print(f"Concatenated String: {result1}")
print(f"String Length: {result2}")
print(f"Uppercase String: {result3}")
print(f"Lowercase String: {result4}")
