# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and constrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.

## Implementation

- I implemented Bubble Sort with nested loops. It worked on a copy, swapped neighbors only when the left value was strictly greater, and stopped early when a pass made no swaps.
- I implemented Merge Sort recursively. It split the list in half until each piece had 0 or 1 items, then merged the sorted halves. The merge used `<=` so tied values kept their original order.
- I added a comparison counter and an optional key function so both sorts could sort track records by play count.

## Results

- Both algorithms matched Python's `sorted()` on every dataset and left the original lists unchanged.
- Doubling the list from 1,000 to 2,000 random values made Bubble Sort's comparisons grow about 4x (496,944 to 1,995,345), while Merge Sort's grew about 2.2x (8,713 to 19,410).
- On an already sorted list of 10, Bubble Sort's early exit needed only 9 comparisons, fewer than Merge Sort's 15. On a reverse-sorted list, Bubble Sort needed 45 and Merge Sort needed 19.

## Edge Cases

- Empty list and single element: both returned the list without errors.
- Already sorted: Bubble Sort finished in one pass.
- Reverse sorted: Bubble Sort's worst case, n(n-1)/2 comparisons.
- Duplicates: both kept every copy.

## Real-World Scenario

I modeled a music library sorted by play count, like a streaming app's "most played" list. Merge Sort fit best for large libraries because of its O(n log n) performance and stability: tracks with the same play count, like Clair de Lune and Canon in D at 540 plays, stayed in the order they were added.
