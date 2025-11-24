from airline_routes import FlightGraph

def main():
    g = FlightGraph()
    print("\n--- Airline Route Management ---\n")


    g.load_from_csv("flights.csv")

    print("\n--- Airline Routes (From Dataset) ---")
    g.display_routes()

    print("\nChecking Shortest Route (BFS):")
    path = g.shortest_route("LAX", "JFK")  
    print("Shortest path:", path)

if __name__ == "__main__":
    main()
