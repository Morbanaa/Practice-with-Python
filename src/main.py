# Basic String Practice

name = input("Enter character name: ").strip().title()

if name:
    names = name.split()

    print(f"Character Name: {name}")
    print(f"First Name: {names[0]}")

    print(f"Last Name: {names[-1]}" if len(names) > 1 else "No last name found...")

    print(f"Characters (excluding spaces): {len(name.replace(" ", ""))}")

    print(f"Uppercase: {name.upper()}")
    print(f"Reversed: {name[::-1]}")

else:
    print("No name found...")