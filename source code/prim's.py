import matplotlib.pyplot as plt
import numpy as np
import geopandas as gpd
from shapely.geometry import Point
import pandas as pd
from matplotlib.patches import Patch
import heapq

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

# 4. Build adjacency list with all edges
def build_graph():
    """Build graph with all edges and distances"""
    graph = {city: [] for city in city_names}
    for i in range(len(city_names)):
        for j in range(i + 1, len(city_names)):
            u, v = city_names[i], city_names[j]
            dist = get_dist(u, v)
            graph[u].append((v, dist))
            graph[v].append((u, dist))
    return graph

graph = build_graph()

# 5. Function to calculate midpoint for text placement
def get_midpoint(city1, city2):
    lat1, lon1 = cities_gps[city1]
    lat2, lon2 = cities_gps[city2]
    return (lon1 + lon2) / 2, (lat1 + lat2) / 2

# 6. Visualization Setup with Table and Edge Weights
fig = plt.figure(figsize=(18, 12), facecolor='#0d1117')
gs = fig.add_gridspec(1, 2, width_ratios=[2.2, 0.8], hspace=0, wspace=0.05)
ax_map = fig.add_subplot(gs[0])
ax_table = fig.add_subplot(gs[1])
ax_map.set_facecolor('#0d1117')
ax_table.set_facecolor('#0d1117')
ax_table.axis('off')

# Prim's algorithm state variables
mst_edges = []
mst_selected_edges = []
rejected_edges = []
total_km = 0.0
visited = set()
priority_queue = []
start_city = "Karachi"
waiting_for_decision = False  # Flag to track if we're waiting for a decision

def prim_init():
    """Initialize Prim's algorithm from start_city"""
    global visited, priority_queue, mst_edges, mst_selected_edges, rejected_edges, total_km, waiting_for_decision
    
    visited.clear()
    mst_edges.clear()
    mst_selected_edges.clear()
    rejected_edges.clear()
    total_km = 0.0
    waiting_for_decision = False
    priority_queue = []
    
    # Start from the chosen city
    visited.add(start_city)
    
    # Add all edges from start city to priority queue
    for neighbor, dist in graph[start_city]:
        heapq.heappush(priority_queue, (dist, start_city, neighbor))
    
    print(f"\n{'='*50}")
    print(f"PRIM'S ALGORITHM - Starting from: {start_city}")
    print(f"{'='*50}")
    print("Click anywhere on the map to process each edge step by step...")

def draw_current_state():
    """Redraw the current state of Prim's algorithm"""
    ax_map.clear()
    ax_table.clear()
    
    ax_map.set_facecolor('#0d1117')
    ax_table.set_facecolor('#0d1117')
    ax_table.axis('off')
    
    # Title
    fig.suptitle(f"Prim's Algorithm for MST – Pakistan Infrastructure\n"
                 f"Starting from: {start_city} | Total MST Cost = {int(round(total_km))} km\n"
                 f"Click to process next edge", 
                 color='white', fontsize=14, y=0.98)
    
    # Layer 1: The Pakistan Map
    pakistan_map.plot(ax=ax_map, color='#21262d', edgecolor='#30363d', linewidth=1)
    
    # Layer 2: Cities
    for city, (lat, lon) in cities_gps.items():
        if city == start_city:
            ax_map.scatter(lon, lat, c='#ffd700', s=180, zorder=5, edgecolors='white', linewidth=2)
            ax_map.text(lon + 0.2, lat + 0.1, f"{city} (Start)", color='#ffd700', fontsize=9, 
                       alpha=0.9, fontweight='bold', zorder=6)
        elif city in visited:
            ax_map.scatter(lon, lat, c='#58a6ff', s=130, zorder=5, edgecolors='white', linewidth=1)
            ax_map.text(lon + 0.2, lat + 0.1, city, color='white', fontsize=9, 
                       alpha=0.9, fontweight='bold', zorder=6)
        else:
            ax_map.scatter(lon, lat, c='#8b8b8b', s=100, zorder=5, edgecolors='white', linewidth=0.5)
            ax_map.text(lon + 0.2, lat + 0.1, city, color='#8b8b8b', fontsize=9, 
                       alpha=0.7, fontweight='bold', zorder=6)

    # Draw rejected edges
    for dist, u, v in rejected_edges:
        y1, x1 = cities_gps[u]
        y2, x2 = cities_gps[v]
        ax_map.plot([x1, x2], [y1, y2], color='#f85149', linewidth=1.5, 
                   linestyle='--', alpha=0.4, zorder=2)
        mid_x, mid_y = get_midpoint(u, v)
        ax_map.text(mid_x, mid_y, f"{int(round(dist))} km", color='#f85149', 
                   fontsize=7, alpha=0.5, ha='center', va='center',
                   bbox=dict(boxstyle="round,pad=0.2", facecolor='#0d1117', alpha=0.7))

    # Draw accepted MST edges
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

    # Draw table
    if mst_selected_edges:
        sorted_edges = sorted(mst_selected_edges, key=lambda x: x[0])
        table_data = []
        for i, (dist, u, v) in enumerate(sorted_edges, 1):
            table_data.append([i, f"{{{u}, {v}}}", f"{int(round(dist))}"])
        
        df = pd.DataFrame(table_data, columns=["", "Edges", "Weight"])
        
        table = ax_table.table(cellText=df.values, colLabels=df.columns,
                               cellLoc='center', loc='center',
                               colColours=['#30363d']*3,
                               colWidths=[0.12, 0.68, 0.20],
                               bbox=[0, 0.2, 1, 0.7])
        
        table.auto_set_font_size(False)
        table.set_fontsize(9)
        table.scale(1.2, 1.5)
        
        for (i, j), cell in table.get_celld().items():
            if i == 0:
                cell.set_text_props(color='white', fontweight='bold')
                cell.set_facecolor('#238636')
            else:
                cell.set_text_props(color='white')
                cell.set_facecolor('#161b22')
            cell.set_edgecolor('#30363d')
        
        ax_table.text(0.5, 0.95, "MST Selected Edges (Prim's Algorithm)", 
                     transform=ax_table.transAxes, ha='center', va='top',
                     color='white', fontsize=11, fontweight='bold')
        
        ax_table.text(0.5, 0.12, f"Total Cost = {int(round(total_km))} km", 
                     transform=ax_table.transAxes, ha='center', va='bottom',
                     color='#7ee787', fontsize=13, fontweight='bold',
                     bbox=dict(boxstyle="round,pad=0.5", facecolor='#161b22', 
                              edgecolor='#7ee787', linewidth=2))
    
    # Legend
    legend_elements = [
        Patch(facecolor='#7ee787', edgecolor='#7ee787', label='MST Edge with Weight'),
        Patch(facecolor='#f85149', edgecolor='#f85149', label='Rejected Edge'),
        Patch(facecolor='#58a6ff', edgecolor='white', label='Visited City'),
        Patch(facecolor='#8b8b8b', edgecolor='white', label='Unvisited City'),
        Patch(facecolor='#ffd700', edgecolor='white', label='Starting City')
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

def process_next_step(event):
    """Process one step of Prim's algorithm on each click"""
    global total_km, waiting_for_decision
    
    # Check if algorithm is complete
    if len(visited) == len(city_names):
        print("\n✅ MST already complete! All cities are connected.")
        return
    
    # Check if there are no more edges to process
    if not priority_queue:
        print("\n✅ No more edges to process! MST found.")
        return
    
    # Get the smallest edge from priority queue
    dist, u, v = heapq.heappop(priority_queue)
    
    print(f"\n--- Processing edge: {{{u}, {v}}} - Distance: {int(round(dist))} km ---")
    
    # Prim's rule: add edge if it connects a visited node to an unvisited node
    if (u in visited and v not in visited) or (v in visited and u not in visited):
        # Accepted - connects visited to unvisited
        new_city = v if u in visited else u
        visited.add(new_city)
        mst_edges.append((u, v))
        mst_selected_edges.append((dist, u, v))
        total_km += dist
        
        print(f"✓ ACCEPTED: {{{u}, {v}}} - {int(round(dist))} km")
        print(f"  Added {new_city} to MST")
        print(f"  Visited cities: {len(visited)}/{len(city_names)}")
        
        # Add all edges from the newly added city to priority queue
        for neighbor, edge_dist in graph[new_city]:
            if neighbor not in visited:
                heapq.heappush(priority_queue, (edge_dist, new_city, neighbor))
    else:
        # Rejected - both nodes are already visited (would create cycle)
        rejected_edges.append((dist, u, v))
        print(f"✗ REJECTED: {{{u}, {v}}} - {int(round(dist))} km")
        print(f"  Reason: Both {u} and {v} are already in MST (would create cycle)")
    
    # Update the display
    draw_current_state()
    
    # Check if algorithm is complete
    if len(visited) == len(city_names):
        print("\n" + "="*50)
        print("🎉 PRIM'S ALGORITHM COMPLETED! 🎉")
        print("="*50)
        total_check = 0
        for dist, u, v in sorted(mst_selected_edges, key=lambda x: x[0]):
            print(f"Edge: {{{u}, {v}}} - Distance: {dist:.2f} km")
            total_check += dist
        print("="*50)
        print(f"Total MST Cost: {total_check:.2f} km")
        print(f"Rounded Total: {int(round(total_check))} km")
        print(f"Starting City: {start_city}")
        print(f"Order of addition: {list(visited)}")
        print("="*50)
    elif not priority_queue:
        print("\n⚠️ No more edges in queue but MST incomplete? This shouldn't happen with a connected graph.")

# Initialize and draw
prim_init()
draw_current_state()

# Connect click event - each click processes ONE edge
fig.canvas.mpl_connect('button_press_event', process_next_step)

plt.tight_layout()
plt.show()