
from collections import deque

# =====================================
# 1. SEARCHING ALGORITHMS
# =====================================

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


def binary_search(arr, target):
    arr = sorted(arr)
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


# =====================================
# 2. SORTING ALGORITHMS
# =====================================

def bubble_sort(arr):
    arr = arr.copy()
    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


def selection_sort(arr):
    arr = arr.copy()
    n = len(arr)

    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# =====================================
# 3. BREADTH FIRST SEARCH (BFS)
# =====================================

def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)
    result = []

    while queue:
        vertex = queue.popleft()
        result.append(vertex)

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return result


# =====================================
# 4. DEPTH FIRST SEARCH (DFS)
# =====================================

def dfs(graph, start):
    visited = set()
    result = []

    def visit(vertex):
        visited.add(vertex)
        result.append(vertex)

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visit(neighbor)

    visit(start)
    return result


# =====================================
# MAIN PROGRAM
# =====================================

def main():

    while True:

        print("\n================================")
        print("       ALGORITHM LAB")
        print("================================")
        print("1. Linear Search")
        print("2. Binary Search")
        print("3. Bubble Sort")
        print("4. Selection Sort")
        print("5. Breadth First Search (BFS)")
        print("6. Depth First Search (DFS)")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        # SEARCHING AND SORTING INPUT
        if choice in ["1", "2", "3", "4"]:

            arr = list(map(int, input(
                "Enter numbers separated by spaces: "
            ).split()))

            if not arr:
                print("Please enter at least one number.")
                continue

            if choice == "1":
                target = int(input("Enter value to search: "))
                result = linear_search(arr, target)

                if result != -1:
                    print("Element found at index:", result)
                else:
                    print("Element not found.")

            elif choice == "2":
                target = int(input("Enter value to search: "))
                sorted_arr = sorted(arr)
                result = binary_search(arr, target)

                if result != -1:
                    print("Sorted array:", sorted_arr)
                    print("Element found at sorted index:", result)
                else:
                    print("Element not found.")

            elif choice == "3":
                print("Original array:", arr)
                print("Sorted array:", bubble_sort(arr))

            elif choice == "4":
                print("Original array:", arr)
                print("Sorted array:", selection_sort(arr))

        # BFS AND DFS INPUT
        elif choice in ["5", "6"]:

            graph = {}

            vertices = input(
                "Enter vertices separated by spaces: "
            ).split()

            for vertex in vertices:
                graph[vertex] = []

            edges = int(input("Enter number of edges: "))

            print("Enter each edge as: vertex1 vertex2")

            for i in range(edges):
                u, v = input(f"Edge {i + 1}: ").split()

                if u in graph and v in graph:
                    graph[u].append(v)
                    graph[v].append(u)
                else:
                    print("Invalid vertex! Please restart this operation.")
                    break

            else:
                start = input("Enter starting vertex: ")

                if start not in graph:
                    print("Invalid starting vertex.")

                elif choice == "5":
                    print("BFS Traversal:", bfs(graph, start))

                elif choice == "6":
                    print("DFS Traversal:", dfs(graph, start))

        elif choice == "0":
            print("Program terminated. Thank you!")
            break

        else:
            print("Invalid choice! Please try again.")


# Run the program
if __name__ == "__main__":
    main()
