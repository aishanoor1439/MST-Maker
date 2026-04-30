import matplotlib.pyplot as plt
import numpy as np
import geopandas as gpd
from shapely.geometry import Point
import pandas as pd
from matplotlib.patches import Patch

# 1. Official Coordinate Dictionary (Precise Lat/Lon)
cities_gps = {
    "Karachi": (24.8607, 67.0011), "Lahore": (31.5204, 74.3587),
    "Islamabad": (33.6844, 73.0479), "Peshawar": (34.0151, 71.5249),
    "Quetta": (30.1798, 66.9750), "Multan": (30.1575, 71.5249),
    "Faisalabad": (31.4504, 73.1350), "Hyderabad": (25.3960, 68.3578),
    "Gilgit": (35.9208, 74.3089), "Gwadar": (25.1216, 62.3253)
}

# 2. Setup the Base Map (Pakistan Administrative Boundaries)
url = "https://raw.githubusercontent.com/python-visualization/folium/master/examples/data/world-countries.json"
world = gpd.read_file(url)
pakistan_map = world[world.name == "Pakistan"]

# Convert city coordinates into a GeoDataFrame for correct plotting
geometry = [Point(lon, lat) for lat, lon in cities_gps.values()]
city_names = list(cities_gps.keys())

# 3. Distance Calculation (Haversine for km)
def get_dist(c1, c2):
    R = 6371.0
    lat1, lon1 = np.radians(cities_gps[c1])
    lat2, lon2 = np.radians(cities_gps[c2])
    dlat, dlon = lat2 - lat1, lon2 - lon1
    a = np.sin(dlat/2)**2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon/2)**2
    c = 2 * np.arctan2(np.sqrt(a), np.sqrt(1-a))
    return R * c

# 4. Generate All Edges (Kruskal's Sort)
all_edges = []
for i in range(len(city_names)):
    for j in range(i + 1, len(city_names)):
        u, v = city_names[i], city_names[j]
        all_edges.append((get_dist(u, v), u, v))
all_edges.sort()

# 5. Union-Find Setup
parent = {city: city for city in city_names}
def find(i):
    if parent[i] == i: return i
    parent[i] = find(parent[i])
    return parent[i]

def union(i, j):
    root_i, root_j = find(i), find(j)
    if root_i != root_j:
        parent[root_i] = root_j
        return True
    return False

# 6. Function to calculate midpoint for text placement
def get_midpoint(city1, city2):
    lat1, lon1 = cities_gps[city1]
    lat2, lon2 = cities_gps[city2]
    return (lon1 + lon2) / 2, (lat1 + lat2) / 2

# 7. Visualization Setup with Table and Edge Weights
fig = plt.figure(figsize=(18, 12), facecolor='#0d1117')
gs = fig.add_gridspec(1, 2, width_ratios=[2.2, 0.8], hspace=0, wspace=0.05)
ax_map = fig.add_subplot(gs[0])
ax_table = fig.add_subplot(gs[1])
ax_map.set_facecolor('#0d1117')
ax_table.set_facecolor('#0d1117')
ax_table.axis('off')

# State variables
mst_edges = []
edge_idx = 0
total_km = 0.0
mst_selected_edges = []
rejected_edges = []
current_edge_info = None  # Store currently processing edge (dist, u, v)

def draw_current_state():
    """Redraw the current state of the algorithm"""
    ax_map.clear()
    ax_table.clear()
    
    ax_map.set_facecolor('#0d1117')
    ax_table.set_facecolor('#0d1117')
    ax_table.axis('off')
    
    # Title
    fig.suptitle(f"Kruskal's Algorithm for MST – Pakistan Infrastructure\nTotal MST Cost = {int(round(total_km))} km\nClick on the map to process next edge", 
                 color='white', fontsize=14, y=0.98)
    
    # Layer 1: The Pakistan Map
    pakistan_map.plot(ax=ax_map, color='#21262d', edgecolor='#30363d', linewidth=1)
    
    # Layer 2: Cities (Blue Points with City Names)
    for city, (lat, lon) in cities_gps.items():
        ax_map.scatter(lon, lat, c='#58a6ff', s=120, zorder=5, edgecolors='white', linewidth=1)
        ax_map.text(lon + 0.2, lat + 0.1, city, color='white', fontsize=9, 
                   alpha=0.9, fontweight='bold', zorder=6)

    # Layer 3: Draw rejected edges
    for dist, u, v in rejected_edges:
        y1, x1 = cities_gps[u]
        y2, x2 = cities_gps[v]
        ax_map.plot([x1, x2], [y1, y2], color='#f85149', linewidth=1.5, 
                   linestyle='--', alpha=0.4, zorder=2)
        mid_x, mid_y = get_midpoint(u, v)
        ax_map.text(mid_x, mid_y, f"{int(round(dist))} km", color='#f85149', 
                   fontsize=7, alpha=0.5, ha='center', va='center',
                   bbox=dict(boxstyle="round,pad=0.2", facecolor='#0d1117', alpha=0.7))

    # Layer 4: Draw accepted MST edges
    for idx, (u, v) in enumerate(mst_edges):
        edge_dist = None
        for d, uu, vv in mst_selected_edges:
            if (u == uu and v == vv) or (u == vv and v == uu):
                edge_dist = d
                break
        
        y1, x1 = cities_gps[u]
        y2, x2 = cities_gps[v]
        ax_map.plot([x1, x2], [y1, y2], color='#7ee787', linewidth=2.5, alpha=0.9, zorder=3)
        
        mid_x, mid_y = get_midpoint(u, v)
        ax_map.text(mid_x, mid_y, f"{int(round(edge_dist))} km", color='#aff5b4', 
                   fontsize=8, fontweight='bold', ha='center', va='center',
                   bbox=dict(boxstyle="round,pad=0.3", facecolor='#1a472a', 
                           edgecolor='#7ee787', alpha=0.85), zorder=7)

    # Draw current processing edge (if any)
    if current_edge_info:
        dist, u, v = current_edge_info
        y1, x1 = cities_gps[u]
        y2, x2 = cities_gps[v]
        # Check if this edge has been decided (if in mst_edges or rejected_edges)
        is_accepted = (u, v) in mst_edges or (v, u) in mst_edges
        is_rejected = any((u == ru and v == rv) or (u == rv and v == ru) for _, ru, rv in rejected_edges)
        
        if not is_accepted and not is_rejected:
            # Show as flashing yellow (currently being considered)
            ax_map.plot([x1, x2], [y1, y2], color='#ffff00', linewidth=4, 
                       linestyle='-', zorder=4, alpha=0.9)
            mid_x, mid_y = get_midpoint(u, v)
            ax_map.text(mid_x, mid_y, f"{int(round(dist))} km", color='yellow', 
                       fontsize=10, fontweight='bold', ha='center', va='center',
                       bbox=dict(boxstyle="round,pad=0.3", facecolor='#0d1117', 
                               edgecolor='yellow', alpha=0.95), zorder=8)
    
    # Draw the table
    if mst_selected_edges:
        sorted_edges = sorted(mst_selected_edges, key=lambda x: x[0])
        
        # Create table data
        table_data = []
        for i, (dist, u, v) in enumerate(sorted_edges, 1):
            table_data.append([i, f"{{{u}, {v}}}", f"{int(round(dist))}"])
        
        # Create DataFrame
        df = pd.DataFrame(table_data, columns=["", "Edges", "Weight"])
        
        # Display table with custom column widths
        table = ax_table.table(cellText=df.values, colLabels=df.columns,
                               cellLoc='center', loc='center',
                               colColours=['#30363d']*3,
                               colWidths=[0.12, 0.68, 0.20],
                               bbox=[0, 0.2, 1, 0.7])
        
        # Style the table
        table.auto_set_font_size(False)
        table.set_fontsize(9)
        table.scale(1.2, 1.5)
        
        # Color cells
        for (i, j), cell in table.get_celld().items():
            if i == 0:  # Header row
                cell.set_text_props(color='white', fontweight='bold')
                cell.set_facecolor('#238636')
            else:
                cell.set_text_props(color='white')
                cell.set_facecolor('#161b22')
            cell.set_edgecolor('#30363d')
        
        # Title for table
        ax_table.text(0.5, 0.95, "MST Selected Edges", 
                     transform=ax_table.transAxes, ha='center', va='top',
                     color='white', fontsize=12, fontweight='bold')
        
        # Total cost at bottom
        ax_table.text(0.5, 0.12, f"Total Cost = {int(round(total_km))} km", 
                     transform=ax_table.transAxes, ha='center', va='bottom',
                     color='#7ee787', fontsize=13, fontweight='bold',
                     bbox=dict(boxstyle="round,pad=0.5", facecolor='#161b22', 
                              edgecolor='#7ee787', linewidth=2))
    
    # Legend
    legend_elements = [
        Patch(facecolor='#7ee787', edgecolor='#7ee787', label='MST Edge with Weight'),
        Patch(facecolor='#f85149', edgecolor='#f85149', label='Rejected Edge'),
        Patch(facecolor='yellow', edgecolor='yellow', label='Currently Processing')
    ]
    
    legend = ax_map.legend(handles=legend_elements, 
                          loc='upper left', 
                          fontsize=9,
                          framealpha=0.9,
                          facecolor='#0d1117',
                          edgecolor='#30363d',
                          labelcolor='white')
    
    legend.get_frame().set_linewidth(1)
    
    ax_map.axis('off')
    ax_table.axis('off')
    plt.draw()

def process_next_edge(event):
    """Process the next edge in Kruskal's algorithm"""
    global edge_idx, total_km, current_edge_info
    
    if edge_idx >= len(all_edges):
        print("\n✅ Algorithm completed! All edges processed.")
        current_edge_info = None
        draw_current_state()
        return
    
    # Show the next edge being considered
    dist, u, v = all_edges[edge_idx]
    current_edge_info = (dist, u, v)
    draw_current_state()
    
    # Wait for next click to decide on this edge
    fig.canvas.mpl_connect('button_press_event', decide_edge)

def decide_edge(event):
    """Decide whether to accept or reject the current edge"""
    global edge_idx, total_km, current_edge_info
    
    if current_edge_info is None:
        return
    
    dist, u, v = current_edge_info
    y1, x1 = cities_gps[u]
    y2, x2 = cities_gps[v]
    
    # Try to add to MST
    if union(u, v):
        # Accepted
        print(f"✓ ACCEPTED: {{{u}, {v}}} - {int(round(dist))} km")
        mst_edges.append((u, v))
        mst_selected_edges.append((dist, u, v))
        total_km += dist
    else:
        # Rejected (would create cycle)
        print(f"✗ REJECTED: {{{u}, {v}}} - {int(round(dist))} km (would create cycle)")
        rejected_edges.append((dist, u, v))
    
    # Move to next edge
    edge_idx += 1
    current_edge_info = None
    
    # If there are more edges, show the next one
    if edge_idx < len(all_edges):
        next_dist, next_u, next_v = all_edges[edge_idx]
        current_edge_info = (next_dist, next_u, next_v)
    
    draw_current_state()
    
    # If all edges processed, print final summary
    if edge_idx >= len(all_edges):
        print("\n" + "="*50)
        print("FINAL MST EDGES (Exact Distances):")
        print("="*50)
        total_check = 0
        for dist, u, v in sorted(mst_selected_edges, key=lambda x: x[0]):
            print(f"Edge: {{{u}, {v}}} - Distance: {dist:.2f} km")
            total_check += dist
        print("="*50)
        print(f"Total MST Cost: {total_check:.2f} km")
        print(f"Rounded Total: {int(round(total_check))} km")
        print("="*50)

# Initial draw
draw_current_state()

# Show first edge to start the process
if all_edges:
    dist, u, v = all_edges[0]
    current_edge_info = (dist, u, v)
    draw_current_state()

# Connect click events
fig.canvas.mpl_connect('button_press_event', decide_edge)

plt.tight_layout()
plt.show()