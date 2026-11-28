# Practice Variables and Data Types

name = "Sora"
age = 18
height = 4.6
gender = "female"
health = 100
alive = True

bonus_health = int(input("Enter bonus health: "))
health += bonus_health

print()

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Height: {height}")
print(f"Gender: {gender}")
print(f"Health: {health}")
print(f"Is alive = {alive}")

print()
print(type(name))
print(type(age))
print(type(height))
print(type(gender))
print(type(health))
print(type(alive))

print()
health += 20
print(f"Updated Health: {health}")
age -= 1
print(f"Updated Age: {age}")
age = str(age)
print(type(age))