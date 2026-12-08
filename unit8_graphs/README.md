# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.


## Implementation

- I represented my music library as an adjacency list: a dictionary that mapped each track to the tracks a listener who liked it would probably enjoy (same composer, same era, or a similar mood). An `add_edge` helper added every connection in both directions.
- I implemented BFS with a `deque` as the queue and a set of visited tracks. Each track was marked visited when it was queued, so no track could be queued twice.
- I added `bfs_levels()` to show how many hops each track was from the start, and an iterative `dfs()` that used a stack so I could compare the two traversals on the same graph.

## Results

- Starting from Clair de Lune, BFS visited Moonlight Sonata and Gymnopedie No. 1 (level 1) before Fur Elise (level 2), and reached The Blue Danube last at level 5.
- DFS on the same graph followed the Moonlight Sonata chain all the way to The Blue Danube first and visited Gymnopedie No. 1 last, even though it was directly connected to the start.
- After I added Arabesque No. 1 with a direct link to Clair de Lune, it moved into level 1 of the updated BFS order without any other changes to the graph.

## Edge Cases

- Different start: starting from The Blue Danube produced a different order, because closeness was measured from the start track.
- Missing start node: a track not in the library (Bolero) returned an empty list instead of crashing.
- Disconnected track: Ave Maria, with no connections, was never reached from Clair de Lune, and BFS from Ave Maria returned only itself.
- One-node graph and empty graph: BFS returned just that node and an empty list.

## Real-World Scenario

I modeled a streaming app's "you might also like" feature. BFS from the track a listener just played returned the closest matches first, so the strongest recommendations came before weaker ones further out. DFS fit a different feature better, like following one chain of related tracks to find more niche music.
