# 🗺️ MST Algorithms Visualizer - Pakistan Cities

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-green)
![Geopandas](https://img.shields.io/badge/Geopandas-GIS-orange)
![Status](https://img.shields.io/badge/Status-Completed-success)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

> **MST Algorithms Visualizer** is an interactive educational tool that demonstrates Kruskal's and Prim's algorithms for finding Minimum Spanning Trees using real geographic distances between major Pakistani cities.

---

## ✨ Key Highlights

✔ Interactive step-by-step algorithm execution
✔ Real geographic coordinates and distances
✔ Dual algorithm comparison (Kruskal vs Prim)
✔ Live visual feedback with color-coded elements
✔ Dynamic results table with running total

---

## 📌 Overview

This project visualizes how **greedy algorithms** solve the **Minimum Spanning Tree (MST)** problem using real-world geographic data from **10 major Pakistani cities**. Users can click through each step to see:

* How Kruskal's algorithm globally selects smallest edges without creating cycles
* How Prim's algorithm grows a single tree by always adding the closest unvisited city
* Real distance calculations between cities using the Haversine formula
* Visual representation on an actual Pakistan administrative map

The application serves as an **interactive teaching tool** for graph algorithms, data structures (Union-Find, Priority Queue), and geographic information visualization.

---

## 🎯 Objectives

* Demonstrate Kruskal's and Prim's algorithms visually
* Calculate and display real distances between Pakistani cities
* Show cycle detection in Kruskal using Union-Find
* Show frontier expansion in Prim using Min-Heap
* Provide click-based step progression for classroom teaching
* Generate MST edge tables with cumulative totals
* Compare both algorithms producing the same optimal result

---

## 🛠️ Technology Stack

* **Language:** Python 3.8+
* **Visualization:** Matplotlib
* **Geographic Data:** Geopandas, Shapely
* **Data Handling:** Pandas, NumPy
* **Distance Calculation:** Haversine formula
* **Map Data:** World countries GeoJSON

---

## 🧩 Algorithm Modules

* Kruskal's Algorithm (Edge-based)
* Prim's Algorithm (Vertex-based)
* Union-Find for Cycle Detection
* Min-Heap Priority Queue
* Coordinate-to-Distance Converter
* Visual Rendering Engine

---

## 🗺️ Cities Included (Geographic Nodes)

* Karachi
* Lahore
* Islamabad
* Peshawar
* Quetta
* Multan
* Faisalabad
* Hyderabad
* Gilgit
* Gwadar

---

## 🧠 Key Features

* ✔ Step-by-step interactive progression
* ✔ Real-time visual feedback (color-coded edges)
* ✔ Side-by-side algorithm comparison
* ✔ Detailed results table with cumulative distance
* ✔ Console logging for technical decisions

---

## 🚀 How to Run the Project

1. Install dependencies: `pip install matplotlib numpy geopandas pandas shapely`
2. Run Kruskal's visualization: `python kruskal_viz.py`
3. Run Prim's visualization: `python prim_viz.py`
4. Click anywhere on the map to process each algorithm step.

---

## 🧪 Testing Performed

* Distance accuracy verified via manual Haversine checks
* Edge case testing (Disconnected nodes/Cycle detection)
* Visual rendering stability on different OS
* Final MST total cost comparison (2599 km verified)

---

## 👤 Author

**Aisha Noor**
Bachelor in Software Engineering – Bahria University Karachi Campus
Diploma in Software Engineering – Aptech

🔗 LinkedIn: https://www.linkedin.com/in/aisha-noor-3520062a6/

---

## 📄 License

This project is developed for academic and educational purposes.
© 2026 – All Rights Reserved.

---

> *Feel free to fork, star ⭐, and contribute! Visualize algorithms, understand MSTs, and explore Pakistani geography!*
