# Practice Numbers and Math Operations

import random

strength = int(input("Enter character strength: "))
weapon_damage = int(input("Enter weapon damage: "))
rand_multi = random.randint(1,3)
critical = random.randint(1,5)
damage = round((strength + weapon_damage) * rand_multi)

print("--- Combat Results ---")
print(f"Strength: {strength}")
print(f"Weapon Damage: {weapon_damage}")
print(f"Damage Multiplier: {rand_multi}")

enemy_health = 150

if critical == 1:
    damage *= 2
    print(f"Critical Hit!")

print(f"Damage before Armor: {damage}")

enemy_armor = random.randint(5,20)
damage = max(0,damage - enemy_armor)
print(f"Enemy Armor: {enemy_armor}")
print(f"Final Damage: {damage}")

print()

print(f"Enemy Health: {enemy_health}")

enemy_health -= damage
if enemy_health < 0:
    enemy_health = 0

print(f"Remaining Health: {enemy_health}")

print(f"Enemy Defeated: {enemy_health == 0}")





