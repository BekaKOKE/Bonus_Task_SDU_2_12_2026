import h3
from collections import Counter



lat = 43.2220
lon = 76.8512

resolution = 9

h3_cell = h3.latlng_to_cell(lat, lon, resolution)

print("Task 2 :", h3_cell)

locations = [
    (43.2220, 76.8512),
    (43.2225, 76.8515),
    (43.2230, 76.8520),
    (43.2300, 76.8600)
]

resolution = 9

h3_cells = []

for lat, lon in locations:
    cell = h3.latlng_to_cell(lat, lon, resolution)
    h3_cells.append(cell)

print("Task 3:")
print(h3_cells)


cell_counts = dict(Counter(h3_cells))

print("Task 4:")
print(cell_counts)

selected_cell = h3_cells[0]

neighbors = h3.grid_disk(selected_cell, 1)

print("Task 5:")
print(selected_cell)

print("Neighboring cells (k=1):")
print(neighbors)


boundary = h3.cell_to_boundary(selected_cell)

print("Task 6:")
for point in boundary:
    print(point)


lat = 43.2220
lon = 76.8512

for res in [7, 8, 9, 10]:
    cell = h3.latlng_to_cell(lat, lon, res)
    print(f"Resolution {res}: {cell}")