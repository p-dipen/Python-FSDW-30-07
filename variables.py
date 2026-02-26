# Python has no command for declaring a variable.
# A variable is created the moment you first assign a value to it. 

x = 5
y = "John"
print(x)
print(y)
print(type(x))
'''
- Primitive data types 
  int
  str
  bool
  float

  <class ...> : this indicates that the value being returned in class object. In python all data types(int, str, list, dict ... etc) are implemented as classes. 
'''

#  Casting - Converting one data type to another

print(type(x))
x = str(x)

print('after assign ',type(x))
# after assign  <class 'str'>

# Convert to int 
z = int('5')

print(type(z)) # <class 'int'>

# Convert to float 
ab = 5

# after converting into float 
ab = float(ab)

print(type(ab), ab)

'''
    Python Data types 
    Built in data types 
        Text Type: str
        Numeric Types: int, float, complex
        Sequence Types: list, tuple, range
        Mapping Type: dict
        Set Types: set, frozenset
        Boolean Type: bool
        Binary Types: bytes, bytearray, memoryview
        None Type: NoneType

        
    
        
    complex = z = 1j

    a + bj = 3 + 4j

    int is a whole number, positive or negative without decimals, of unlimited length

    floating point number is a number, positive or negative, containing one or more decimals

    x = 1.10
    y = 1.0
    z = -35.59
    Float can also be scientifc numbers with an "e" to indicate the power of 10.

    Complex numbers are written with a "j" as the imaginary part:
    X = 3 + 5j
    y = 5j
    z = -5j

'''

y = 5j
print(type(y))