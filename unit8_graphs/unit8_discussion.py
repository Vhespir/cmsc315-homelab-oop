"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

SCENARIO:
A music library (continued from Units 4-7). Each track is a node, and
an edge connects two tracks that a listener who likes one would probably
enjoy (same composer, same era, or a similar mood). BFS from a track a
listener just played gives recommendations, closest matches first, like
a streaming app's "you might also like" list.

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    # Edge case: a start node that isn't in the graph returns an empty list
    # instead of crashing with a KeyError. This also covers an empty graph.
    if start not in graph:
        return []

    # Nodes are marked visited when they are QUEUED, not when they are taken
    # out. That way a node reachable from two neighbors can't be queued twice.
    visited = {start}

    # A queue is first-in, first-out. Nodes come out in the same order they
    # were discovered, so every node 1 edge away is visited before any node
    # 2 edges away. That is what makes BFS go level by level.
    queue = deque([start])
    order = []

    while queue:
        # Take the node that has been waiting the longest (the front).
        node = queue.popleft()
        order.append(node)

        # Neighbors go to the BACK of the queue, so they wait behind the
        # nodes that were found earlier (the ones closer to the start).
        # graph.get() treats a node with no entry as having no neighbors.
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    # How BFS differs from DFS: depth-first search uses a STACK and takes
    # from the back (pop()), so it follows one branch as deep as it can
    # before backing up. BFS spreads out evenly from the start instead.
    return order


def bfs_levels(graph, start):
    # Same idea as bfs(), but records how many edges ("hops") each node is
    # from the start. Used to show that BFS really visits level by level.
    if start not in graph:
        return {}
    levels = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph.get(node, []):
            if neighbor not in levels:
                levels[neighbor] = levels[node] + 1
                queue.append(neighbor)
    return levels


def dfs(graph, start):
    # Depth-first search for comparison. The only real change from bfs() is
    # a stack (list, take from the back) instead of a queue.
    if start not in graph:
        return []
    visited = set()
    stack = [start]
    order = []
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        # Reversed so the first-listed neighbor is explored first.
        for neighbor in reversed(graph.get(node, [])):
            if neighbor not in visited:
                stack.append(neighbor)
    return order


def add_edge(graph, a, b):
    # Recommendations work both ways, so every edge is added in both
    # directions. setdefault() creates the node if it doesn't exist yet.
    graph.setdefault(a, [])
    graph.setdefault(b, [])
    if b not in graph[a]:
        graph[a].append(b)
    if a not in graph[b]:
        graph[b].append(a)


def print_graph(graph):
    # Shows the adjacency list one node per line: track -> connected tracks.
    for node, neighbors in graph.items():
        print(f"  {node:18} -> {', '.join(neighbors) if neighbors else '(no connections)'}")


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    print("\n=== GRAPH STRUCTURE ===")

    # Nodes are tracks from my music library (the same tracks as Unit 7).
    # An edge means a listener who likes one track would likely enjoy the other:
    #   - Clair de Lune, Gymnopedie No. 1, Moonlight Sonata: calm piano pieces
    #   - Moonlight Sonata, Fur Elise: both Beethoven
    #   - Canon in D, Spring: both Baroque
    #   - Fur Elise, Canon in D: popular beginner classical pieces
    #   - Spring, The Blue Danube: bright orchestral pieces
    # The graph is an adjacency list: a dictionary that maps each track to
    # the list of tracks it is connected to.
    graph = {}
    add_edge(graph, "Clair de Lune", "Moonlight Sonata")
    add_edge(graph, "Clair de Lune", "Gymnopedie No. 1")
    add_edge(graph, "Moonlight Sonata", "Fur Elise")
    add_edge(graph, "Gymnopedie No. 1", "Moonlight Sonata")
    add_edge(graph, "Fur Elise", "Canon in D")
    add_edge(graph, "Canon in D", "Spring")
    add_edge(graph, "Spring", "The Blue Danube")

    print(f"{len(graph)} tracks:")
    print_graph(graph)

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")

    # Start from the track the listener just played. BFS visits its direct
    # neighbors first (level 1: the strongest recommendations), then their
    # neighbors (level 2), and so on outward.
    start = "Clair de Lune"
    print(f"Listener just played: {start}")
    print("BFS order:", " -> ".join(bfs(graph, start)))

    # Group the tracks by level to show the level-by-level order.
    levels = bfs_levels(graph, start)
    for level in sorted(set(levels.values())):
        tracks = [t for t, hops in levels.items() if hops == level]
        print(f"  Level {level}: {', '.join(tracks)}")

    # DFS on the same graph, for comparison. It dives down one chain first,
    # so it reaches far-away tracks like The Blue Danube before Gymnopedie No. 1,
    # even though Gymnopedie No. 1 is directly connected to the start.
    print("DFS order:", " -> ".join(dfs(graph, start)))

    # Add a new track. Arabesque No. 1 is another calm Debussy piano piece,
    # so it connects to Clair de Lune and Gymnopedie No. 1. Being directly
    # connected to the start, it should land in level 1 of the new traversal.
    print("\nAdded: Arabesque No. 1 (connected to Clair de Lune and Gymnopedie No. 1)")
    add_edge(graph, "Arabesque No. 1", "Clair de Lune")
    add_edge(graph, "Arabesque No. 1", "Gymnopedie No. 1")
    print("Updated BFS order:", " -> ".join(bfs(graph, start)))
    print(f"Arabesque No. 1 is now level {bfs_levels(graph, start)['Arabesque No. 1']}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # 1. Different start: the same graph gives a different order, because
    #    "closest" is measured from wherever the listener starts.
    print("1. Start from The Blue Danube:")
    print("   ", " -> ".join(bfs(graph, "The Blue Danube")))

    # 2. Missing start node: a track that isn't in the library returns an
    #    empty list instead of crashing.
    print("2. Start from a track not in the library (Bolero):")
    print("   ", bfs(graph, "Bolero"))

    # 3. Disconnected graph: Ave Maria is added with no connections. BFS from
    #    Clair de Lune never reaches it, and BFS from Ave Maria returns only itself.
    graph["Ave Maria"] = []
    print("3. Disconnected track (Ave Maria, no connections):")
    print("    Reached from Clair de Lune?", "Ave Maria" in bfs(graph, "Clair de Lune"))
    print("    BFS from Ave Maria:", bfs(graph, "Ave Maria"))

    # 4. Graph with only one node: BFS returns just that node.
    print("4. One-track graph:")
    print("   ", bfs({"Clair de Lune": []}, "Clair de Lune"))

    # 5. Empty graph: nothing to visit, so BFS returns an empty list.
    print("5. Empty graph:")
    print("   ", bfs({}, "Clair de Lune"))


if __name__ == "__main__":
    main()
