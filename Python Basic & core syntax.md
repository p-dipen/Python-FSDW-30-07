Python Basic & core syntax
Variables & data types
Indentation & code blocks
`pass` statement

```python
def future_logic():
    pass
```

2. Data types
   Mutable Ordered Use Case
   List - Y y Dynamic collection
   Tuple N y Fixed data, safety
   Set Y n Unique Values
   Dict Y N(keys) Key-value mapping

```python
user = { "name": "Dipen", "role":"Engineer"} # Dict
skills = {"Python", "AWS", "SQL"} # No duplicates are allowed over here - Set
List = []
Tuple = ()
```

3. Loops & Control Flow

```python
for i in range(6):
    print(i) # 0 to 5

fruits = ["apple","Banana", "Cherry"]
for x in fruits:
    if x == "Banana":
        continue
    print(x)

for x in range(0,1):
    pass

for i in range(1,6):
    print("*"*i)
```

4. Functions (very important)

```python
def countdown(n):
    if n == 0:
        return
    print(n)
    countdown(n-1)
```

5. Operators

identity operators (a is b)
memebership operators ("a" in "apple")
Bitwise operators

6. Strings & manipulation

7. Modules & imoprts
   **init**.py

8. Virtual enviorments & pip

9. Exceptions & error handling
