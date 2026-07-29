# 1. Store a delivery route as a fixed (latitude, longitude) tuple
gps_coordinates = (40.7128, -74.0060)

# 2. Access individual values via indexing
latitude = gps_coordinates[0]
longitude = gps_coordinates[1]
print(f"Latitude: {latitude}, Longitude: {longitude}")

# 3. Demonstrate that attempting to modify a tuple raises an error
try:
    gps_coordinates[0] = 34.0522  # Trying to change the latitude
except TypeError as error:
    print(f"Error caught successfully! Tuples are immutable: {error}")