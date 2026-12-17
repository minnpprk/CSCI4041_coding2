# Sample building data for the CrushCampus greedy project
# The positions and XP values are examples for testing.

player_pos = (0, 0)

buildings = [
    {"name": "Ford Hall", "x": 12, "z": 10, "required_breaks": 20, "collapse_xp": 60},
    {"name": "Northrop", "x": 40, "z": 18, "required_breaks": 39, "collapse_xp": 150},
    {"name": "Building C", "x": 8, "z": 25, "required_breaks": 28, "collapse_xp": 100},
    {"name": "Building D", "x": 30, "z": 5, "required_breaks": 22, "collapse_xp": 60},
]

print("Player position:", player_pos)
print("Available buildings:")

for building in buildings:
    print(building["name"], "-", building["required_breaks"], "breaks,", building["collapse_xp"], "XP")
