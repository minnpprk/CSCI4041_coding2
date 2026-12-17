import math

# Building data from the CrushCampus Northrop scene
# Player starts near Coffman Memorial Union.

player_pos = (16.0, -139.99)

buildings = [
    {"name": "Walter Library", "x": -28.964, "z": -46.5, "required_breaks": 35, "collapse_xp": 150},
    {"name": "Tate Hall", "x": 28.572, "z": -46.04, "required_breaks": 40, "collapse_xp": 150},
    {"name": "Johnston Hall", "x": -28.268, "z": -20.324, "required_breaks": 20, "collapse_xp": 60},
    {"name": "Morrill Hall", "x": 28.268, "z": -20.236, "required_breaks": 23, "collapse_xp": 60},
    {"name": "Northrop Memorial Auditorium", "x": 0.0, "z": 8.0, "required_breaks": 39, "collapse_xp": 150},
]

print("Player position:", player_pos)
print("Available buildings:")

for building in buildings:
    print(building["name"], "-", building["required_breaks"], "breaks,", building["collapse_xp"], "XP")


def calculate_efficiency(player, building):
    distance = math.dist(player, (building["x"], building["z"]))
    travel_time = distance / 5
    break_time = building["required_breaks"] * 2
    total_time = travel_time + break_time
    return building["collapse_xp"] * 60 / total_time


print("\nBuilding efficiency:")
for building in buildings:
    efficiency = calculate_efficiency(player_pos, building)
    print(building["name"], "-", round(efficiency), "XP/min")

def select_best_target(player, buildings):
    best = None
    best_efficiency = -1

    for building in buildings:
        efficiency = calculate_efficiency(player, building)
        if efficiency > best_efficiency:
            best = building
            best_efficiency = efficiency

    return best


best = select_best_target(player_pos, buildings)

if best is not None:
    print("\nRecommended target:", best["name"])
    print("Efficiency:", round(calculate_efficiency(player_pos, best)), "XP/min")
