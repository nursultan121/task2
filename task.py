def triple_attack(damage_one, damage_two, damage_three):
    return damage_one + damage_two + damage_three

a, b, c = int(input()), int(input()), int(input())

print(triple_attack(a, b, c))