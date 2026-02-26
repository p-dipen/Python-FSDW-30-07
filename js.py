# Convert this Python dictionary into JSON:

# {"name": "Dipen", "skills": ["Python", "React"], "age": 29}

# Convert this JSON string back into Python:

# {"city": "Toronto", "temperature": -3}

# How do you pretty print JSON with indentation?

import camelcase

c = camelcase.CamelCase()

txt = "hello world"

print(c.hump(txt)) # Hello World
