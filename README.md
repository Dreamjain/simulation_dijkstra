# 🗺️ Dijkstra Algorithm Simulation

A Flask-based interactive demonstration that compares a **heap-based optimized Dijkstra implementation** with a basic Dijkstra implementation and reports the resulting route, distance, and timing.

## 🖼️ Application Flow

```mermaid
flowchart LR
    U[Browser] --> F[Flask App]
    F --> G[Random Weighted Graph]
    F --> O[Optimized Dijkstra<br/>heapq]
    F --> B[Basic Dijkstra]
    O --> R[Shortest Path + Distance]
    O --> T1[Optimized Timing]
    B --> T2[Basic Timing]
    R --> J[JSON Response]
    T1 --> J
    T2 --> J
    J --> U
```

## 🧠 What the Project Does

- Generates a weighted graph with **50 nodes**.
- Finds a shortest route between a selected source and destination.
- Uses `heapq` for the optimized Dijkstra implementation.
- Runs both implementations repeatedly and reports timing values.
- Returns the result as JSON to the frontend.

## 🧰 Technology

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)

## 📁 Project Structure

```text
.
├── app.py
└── templates/
    └── index.html
```

## 🚀 Run Locally

```bash
pip install flask
python app.py
```

Then open the local Flask address shown in the terminal.

> The graph is randomly generated when the application starts, so individual benchmark results can vary between runs.

## 📌 Status

Completed algorithm visualization / learning project.

## 👨‍💻 Author

**Dreamjain** — [GitHub](https://github.com/Dreamjain)
