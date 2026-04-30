It looks like the issues you're seeing are likely due to **hidden non-breaking space characters** (often introduced when copying from certain editors or PDFs) and some **spacing inconsistencies** in the Markdown syntax. These can prevent GitHub or other viewers from rendering lists, tables, and code blocks correctly.

I have cleaned up the formatting, fixed the spacing for the badges/lists, and ensured the tables are structured properly.

### Fixed README.md

```markdown
# 🗺️ MST Algorithms Visualizer - Pakistan Cities

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-green)
![Geopandas](https://img.shields.io/badge/Geopandas-GIS-orange)
![Status](https://img.shields.io/badge/Status-Completed-success)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

> **MST Algorithms Visualizer** is an interactive educational tool that demonstrates Kruskal's and Prim's algorithms for finding Minimum Spanning Trees using real geographic distances between major Pakistani cities.

---

## ✨ Key Highlights

* ✔ Interactive step-by-step algorithm execution
* ✔ Real geographic coordinates and distances
* ✔ Dual algorithm comparison (Kruskal vs Prim)
* ✔ Live visual feedback with color-coded elements
* ✔ Dynamic results table with running total

---

## 📌 Overview

This project visualizes how **greedy algorithms** solve the **Minimum Spanning Tree (MST)** problem using real-world geographic data from **10 major Pakistani cities**. Users can click through each step to see:

* How Kruskal's algorithm globally selects smallest edges without creating cycles.
* How Prim's algorithm grows a single tree by always adding the closest unvisited city.
* Real distance calculations between cities using the Haversine formula.
* Visual representation on an actual Pakistan administrative map.

The application serves as an **interactive teaching tool** for graph algorithms, data structures (Union-Find, Priority Queue), and geographic information visualization.

---

## 🎯 Objectives

* Demonstrate Kruskal's and Prim's algorithms visually.
* Calculate and display real distances between Pakistani cities.
* Show cycle detection in Kruskal using Union-Find.
* Show frontier expansion in Prim using Min-Heap.
* Provide click-based step progression for classroom teaching.
* Generate MST edge tables with cumulative totals.
* Compare both algorithms producing the same optimal result.

---

## 🗺️ Cities Included

| City | Coordinates |
| :--- | :--- |
| Karachi | 24.8607°N, 67.0011°E |
| Lahore | 31.5204°N, 74.3587°E |
| Islamabad | 33.6844°N, 73.0479°E |
| Peshawar | 34.0151°N, 71.5249°E |
| Quetta | 30.1798°N, 66.9750°E |
| Multan | 30.1575°N, 71.5249°E |
| Faisalabad | 31.4504°N, 73.1350°E |
| Hyderabad | 25.3960°N, 68.3578°E |
| Gilgit | 35.9208°N, 74.3089°E |
| Gwadar | 25.1216°N, 62.3253°E |

---

## 🛠️ Technology Stack

* **Language:** Python 3.8+
* **Visualization:** Matplotlib
* **Geographic Data:** Geopandas, Shapely
* **Data Handling:** Pandas, NumPy
* **Map Data:** World countries GeoJSON
* **Distance Calculation:** Haversine formula

---

## 🧩 Algorithm Modules

### Kruskal's Algorithm
* Edge-based global minimum selection.
* Union-Find data structure for cycle detection.
* Pre-sorted edge processing.
* Multiple tree merging strategy.

### Prim's Algorithm
* Vertex-based local growth.
* Min-Heap priority queue implementation.
* Single tree expansion from starting city.
* Dynamic frontier edge updates.

---

## 🎨 Visual Elements

| Color | Meaning |
| :--- | :--- |
| 🟢 Green Edge | Accepted MST edge with weight |
| 🔴 Red Dashed | Rejected edge (creates cycle) |
| 🟡 Yellow Flash | Currently processing edge |
| 🔵 Blue City | Visited/Connected city |
| ⚪ Gray City | Unvisited city |
| ⭐ Gold City | Starting city (Prim's only) |

---

## 📊 MST Results

Both algorithms produce the same Minimum Spanning Tree with a **total cost of 2599 km**:

| Step | Edge | Weight (km) |
| :--- | :--- | :--- |
| 1 | {Lahore, Faisalabad} | 116 |
| 2 | {Islamabad, Peshawar} | 145 |
| 3 | {Karachi, Hyderabad} | 148 |
| 4 | {Multan, Faisalabad} | 210 |
| 5 | {Islamabad, Faisalabad} | 248 |
| 6 | {Islamabad, Gilgit} | 274 |
| 7 | {Quetta, Multan} | 437 |
| 8 | {Karachi, Gwadar} | 472 |
| 9 | {Quetta, Hyderabad} | 549 |

---

## 🚀 How to Run the Project

### 1. Install dependencies:
```bash
pip install matplotlib numpy geopandas pandas shapely
```

### 2. Run Kruskal's Algorithm:
```bash
python kruskal_viz.py
```

### 3. Run Prim's Algorithm:
```bash
python prim_viz.py
```

### 4. Interaction:
**Click anywhere on the map** to process each edge step-by-step. Console output shows detailed decisions.

---

## 🧪 Algorithm Comparison

| Aspect | Kruskal | Prim |
| :--- | :--- | :--- |
| **Approach** | Edge-based | Vertex-based |
| **Starting Point** | None (global) | Requires starting city |
| **Growth Pattern** | Multiple trees merging | Single tree expanding |
| **Cycle Detection** | Union-Find | Implicit (unvisited only) |
| **Edge Processing** | Pre-sorted globally | Dynamic from frontier |
| **Data Structure** | Disjoint Set Union | Min-Heap Priority Queue |
| **Time Complexity** | O(E log E) | O(E log V) |
| **Best For** | Sparse graphs | Dense graphs |

---

## 💡 Teaching Applications

This visualizer is ideal for:

* **Classroom Demonstrations** - Interactive step-by-step execution.
* **Algorithm Comparison** - Side-by-side understanding of greedy approaches.
* **Data Structure Visualization** - See Union-Find and Priority Queues in action.
* **Geographic Applications** - Real-world context for theoretical algorithms.
* **Graph Theory Education** - Visual explanation of MST properties.

---

## 📝 Console Output Example
```text
==================================================
PRIM'S ALGORITHM - Starting from: Karachi
==================================================

--- Processing edge: {Karachi, Hyderabad} - 148 km ---
✓ ACCEPTED: {Karachi, Hyderabad} - 148 km
  Added Hyderabad to MST
  Visited cities: 2/10

--- Processing edge: {Karachi, Gwadar} - 472 km ---
✓ ACCEPTED: {Karachi, Gwadar} - 472 km
  Added Gwadar to MST
  Visited cities: 3/10
```

---

## 🔬 Key Technical Implementations

### Haversine Distance Formula
```python
def get_dist(c1, c2):
    R = 6371.0  # Earth's radius in km
    lat1, lon1 = np.radians(cities_gps[c1])
    lat2, lon2 = np.radians(cities_gps[c2])
    dlat, dlon = lat2 - lat1, lon2 - lon1
    a = np.sin(dlat/2)**2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon/2)**2
    return 2 * R * np.arctan2(np.sqrt(a), np.sqrt(1-a))
```

### Union-Find for Kruskal
```python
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
```

### Min-Heap for Prim
```python
import heapq
heapq.heappush(priority_queue, (distance, city, neighbor))
dist, u, v = heapq.heappop(priority_queue)
```

---

## 👤 Author

**Aisha Noor**  
Bachelor in Software Engineering – Bahria University Karachi Campus  
Diploma in Software Engineering – Aptech  

🔗 LinkedIn: [Aisha Noor](https://www.linkedin.com/in/aisha-noor-3520062a6/)

---

## 📄 License

This project is developed for **academic and educational purposes**.  
© 2026 – All Rights Reserved.

---

> *Feel free to fork, star ⭐, and contribute! Visualize algorithms, understand MSTs, and explore Pakistani geography!*
```
