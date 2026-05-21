str = "Hello, World!"
print(str[0:5])  # Output: Hello
print(str[7:12]) # Output: World
print(str[:5])   # Output: Hello
print(str[7:])   # Output: World!
print(str[-6:-1]) # Output: World
print(str[-1])    # Output: !
print(str[:])     # Output: Hello, World!
print(str[-len(str):]) # Output: Hello, World!
print(str[::2])  # Output: Hlo ol!


