
# DSA Final Project — Airline Route Management System

This project implements a simple Airline Route Management System using core Data Structures & Algorithms concepts.  
It demonstrates:

- Linked Lists
- Graphs (Adjacency List)
- Breadth-First Search (BFS)
- Object-Oriented Programming

---

## ✈️ Project Summary

This system treats airports as nodes and flight routes as directed edges.  
Each airport stores its outgoing flights in a Linked List, and the whole network is managed using a Graph.

The program allows you to:

- Add airports
- Add one-way or two-way routes
- Remove airports/routes
- Display all routes
- Find the shortest path (fewest stops) using BFS

---

## Data Structures Used

### 1 Linked List

Each airport has a linked list storing its outgoing flights.

**Why Linked List?**  

- Dynamic size  
- Easy insertion  
- Perfect for storing multiple destinations

### 2️ Graph (Adjacency List)

A dictionary example:

```python
{
  "LHE": LinkedList(),
  "KHI": LinkedList(),
  "ISB": LinkedList()
}
```

**Why adjacency list?**  

- Efficient  
- Easy traversal  
- Common real-world graph model

### 3️ BFS (Breadth-First Search)

Used to find the shortest path (least number of hops).

**Why BFS?**  

- Fast  
- Works perfectly with unweighted routes  
- Covered in the DSA course

---

## Project File Structure

Inside your `DSA-Project` folder:

```DSA-Project/
│
├── airline_routes.py      # All classes + LinkedList + Graph+BFS logic
├── main.py                # Demo / main program
└── README.md              # Project explanation
```

*(Optional: If you created `test_airlineroutes.py`, you can remove it.)*

---

## How to Run in VS Code

**Step 1 — Open Project Folder**  

- Open VS Code  
- Click `File → Open Folder`  
- Select your `DSA-Project` folder  

**Step 2 — Run `main.py`**  

- Open Terminal inside VS Code and run:  

```bash
python main.py
```

```bash
You will see output like:

--- Airline Routes ---
LHE -> ISB, KHI
ISB -> KHI
KHI -> UET

Shortest path: ['LHE', 'KHI', 'UET']
```
