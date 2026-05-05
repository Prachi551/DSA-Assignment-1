# ---------------- BST ----------------
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.data:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root

def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)

def search(root, key):
    if root is None:
        return False
    if root.data == key:
        return True
    if key < root.data:
        return search(root.left, key)
    return search(root.right, key)

def min_value_node(node):
    while node.left:
        node = node.left
    return node

def delete(root, key):
    if root is None:
        return root
    if key < root.data:
        root.left = delete(root.left, key)
    elif key > root.data:
        root.right = delete(root.right, key)
    else:
        if root.left is None:
            return root.right
        elif root.right is None:
            return root.left
        temp = min_value_node(root.right)
        root.data = temp.data
        root.right = delete(root.right, temp.data)
    return root


# ---------------- GRAPH + BFS + DFS ----------------
from collections import deque

class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v):
        self.graph.setdefault(u, []).append(v)

    def bfs(self, start):
        visited = set()
        q = deque([start])
        visited.add(start)

        print("BFS:", end=" ")
        while q:
            node = q.popleft()
            print(node, end=" ")
            for nbr in self.graph.get(node, []):
                if nbr not in visited:
                    visited.add(nbr)
                    q.append(nbr)
        print()

    def dfs(self, node, visited):
        visited.add(node)
        print(node, end=" ")
        for nbr in self.graph.get(node, []):
            if nbr not in visited:
                self.dfs(nbr, visited)


# ---------------- HASH TABLE ----------------
class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hash(self, key):
        return key % self.size

    def insert(self, key, value):
        idx = self.hash(key)
        for i, (k, v) in enumerate(self.table[idx]):
            if k == key:
                self.table[idx][i] = (key, value)
                return
        self.table[idx].append((key, value))

    def get(self, key):
        idx = self.hash(key)
        for k, v in self.table[idx]:
            if k == key:
                return v
        return None

    def delete(self, key):
        idx = self.hash(key)
        for i, (k, v) in enumerate(self.table[idx]):
            if k == key:
                del self.table[idx][i]
                return True
        return False

    def display(self):
        print("Hash Table:")
        for i, bucket in enumerate(self.table):
            print(i, "->", bucket)


# ---------------- MAIN DEMO ----------------
if __name__ == "__main__":

    # BST Demo
    print("\n--- BST ---")
    root = None
    for x in [10, 5, 20, 3, 7]:
        root = insert(root, x)

    print("Inorder:", end=" ")
    inorder(root)
    print("\nSearch 7:", search(root, 7))

    root = delete(root, 10)
    print("After delete 10:", end=" ")
    inorder(root)
    print()

    # Graph + BFS + DFS
    print("\n--- Graph ---")
    g = Graph()
    edges = [("A","B"), ("A","C"), ("B","D"), ("C","E")]
    for u, v in edges:
        g.add_edge(u, v)

    g.bfs("A")
    print("DFS:", end=" ")
    g.dfs("A", set())
    print()

    # Hash Table Demo
    print("\n--- Hash Table ---")
    ht = HashTable(5)
    for k, v in [(1,10), (6,60), (11,110), (2,20)]:
        ht.insert(k, v)

    ht.display()
    print("Get 6:", ht.get(6))
    ht.delete(6)
    print("After delete:")
    ht.display()



# This assignment demonstrates BST operations, graph traversal (BFS/DFS), and hash table with separate chaining including collision handling.

