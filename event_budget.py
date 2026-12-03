# Event budget calculator
# Practice file: change the numbers, add items, commit, push.

guests = 80
price_per_head = 85  # food + drinks, in dollars

extras = {
    "venue": 1500,
    "flowers": 300,
    "photographer": 800,
}

food_total = guests * price_per_head
extras_total = sum(extras.values())
grand_total = food_total + extras_total

print(f"Guests: {guests}")
print(f"Food and drinks: ${food_total}")
for item, cost in extras.items():
    print(f"  {item}: ${cost}")
print(f"Total: ${grand_total}")
print(f"Cost per guest: ${grand_total / guests:.2f}")
