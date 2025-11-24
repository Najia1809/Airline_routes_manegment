class Node:
    def __init__(self, dest):
        self.dest = dest
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, dest):
        newNode = Node(dest)
        if self.head is None:
            self.head = newNode
        else:
            temp = self.head
            while temp.next is not None:
                temp = temp.next
            temp.next = newNode

    def remove(self, dest):
        prev = None
        temp = self.head

        while temp is not None:
            if temp.dest == dest:
                if prev is None:
                    self.head = temp.next
                else:
                    prev.next = temp.next
                return True
            prev = temp
            temp = temp.next
        return False

    def to_list(self):
        arr = []
        temp = self.head
        while temp is not None:
            arr.append(temp.dest)
            temp = temp.next
        return arr


class FlightGraph:
    def __init__(self):
        self.graph = {}

    def add_airport(self, code):
        code = code.upper()
        if code not in self.graph:
            self.graph[code] = LinkedList()

    def add_route(self, src, dest):
        src = src.upper()
        dest = dest.upper()

        self.add_airport(src)
        self.add_airport(dest)

        self.graph[src].insert(dest)

    def remove_route(self, src, dest):
        src = src.upper()
        dest = dest.upper()
        if src in self.graph:
            return self.graph[src].remove(dest)
        return False

    def display_routes(self):
        for airport in self.graph:
            neighbors = self.graph[airport].to_list()
            if len(neighbors) == 0:
                print(airport, "-> No outgoing flights")
            else:
                print(airport, "->", neighbors)

    def shortest_route(self, start, goal):
        start = start.upper()
        goal = goal.upper()

        if start not in self.graph or goal not in self.graph:
            return None

        queue = [[start]]
        visited = set([start])

        while queue:
            path = queue.pop(0)
            node = path[-1]

            if node == goal:
                return path

            for nbr in self.graph[node].to_list():
                if nbr not in visited:
                    visited.add(nbr)
                    new_path = list(path)
                    new_path.append(nbr)
                    queue.append(new_path)

        return None


    def load_from_csv(self, file_path):
        import csv
        with open(file_path, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                src = row.get("origin")
                dest = row.get("dest")
                if src and dest:
                    self.add_route(src, dest)
