def calculate_grade(score: int) -> str:
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    return "C"

num = int(input("Enter marks to calculate: "))
print("\nGrade:",calculate_grade(num))







# Default arguments, *args, **kwargs
def greet(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}!"

print(greet("Appu", "Welcome"))
nam = input("Enter name to greet :")
print(greet(nam))

'''---------- KEY CONCEPTS ----------'''
# | Concept          | Purpose                 | Example            |
# | ---------------- | ----------------------- | ------------------ |
# | `def`            | Create function         | `def greet():`     |
# | Parameter        | Input to function       | `name`             |
# | Type Hint        | Expected data type      | `score: int`       |
# | Return Type Hint | Expected return type    | `-> str`           |
# | Docstring        | Function description    | `"""Text"""`       |
# | `if`             | Check condition         | `if score >= 90`   |
# | `elif`           | Additional condition    | `elif score >= 80` |
# | `return`         | Send result back        | `return "A"`       |
# | Default Argument | Value used if not given | `greeting="Hello"` |
# | f-string         | String formatting       | `f"{name}"`        |

