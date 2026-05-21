str="Tarek Rahman"
print(str.upper())          # Output: TAREK RAHMAN
print(str.lower())          # Output: tarek rahman
print(str.capitalize())     # Output: Tarek rahman
print(str.title())          # Output: Tarek Rahman
print(str.count('a'))       # Output: 3
print(str.find('Rahman'))   # Output: 6
print(str.replace('Tarek', 'Mr. Tarek'))  # Output: Mr. Tarek Rahman
print(str.strip())          # Output: Tarek Rahman
print(str.split())          # Output: ['Tarek', 'Rahman']
print('-'.join(['Tarek', 'Rahman']))  # Output: Tarek-Rahman
print(str.startswith('Tarek'))  # Output: True
print(str.endswith('Rahman'))    # Output: True
print(str.isalpha())        # Output: False (because of space)
print(str.isdigit())        # Output: False
print(str.swapcase())       # Output: tAREK rAHMAN
print(str.center(20))       # Output: '    Tarek Rahman    '
print(str.zfill(20))        # Output: '0000000Tarek Rahman'
print(str.encode())         # Output: b'Tarek Rahman'
print(str.partition(' '))   # Output: ('Tarek', ' ', 'Rahman')
print(str.rfind('a'))      # Output: 10
print(str.rsplit())         # Output: ['Tarek', 'Rahman']
print(str.lstrip('T'))     # Output: 'arek Rahman'
print(str.rstrip('n'))     # Output: 'Tarek Rahma'
print(str.format())         # Output: Tarek Rahman
print(str.index('Rahman'))  # Output: 6
print(str.islower())       # Output: False
print(str.isupper())       # Output: False
print(str.istitle())       # Output: True
print(str.maketrans('a', 'o'))  # Output: {97: 111}
print(str.translate(str.maketrans('a', 'o')))  # Output: Torek Rohmon
print(str.expandtabs())    # Output: Tarek Rahman
print(str.count('R'))       # Output: 1
