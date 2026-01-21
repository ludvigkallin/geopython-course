#%%
import geopandas as gpd
import matplotlib.pyplot as plt

# The modern way is to load directly from a URL or a local file
# This URL points to the official Natural Earth data
url = "https://naciscdn.org/naturalearth/110m/cultural/ne_110m_admin_0_countries.zip"

try:
    # GeoPandas is smart enough to unzip and read the shapefile from a URL
    world = gpd.read_file(url)
    print(f"Map loaded successfully! Found {len(world)} countries.")
except Exception as e:
    print(f"Error loading map: {e}")

# Display the map
print("Generating plot...")
fig, ax = plt.subplots(figsize=(10, 6))
world.plot(ax=ax)
plt.title("World Map")

# Use 'block=True' to force the window to stay open
plt.show(block=True) 

print("Done!")
# If you want to see the first few rows of data:
print(world.head())

#%%
