"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.

SCENARIO:
A music library (continued from Units 4-6). Tracks are sorted by play
count, like a streaming app building a "most played" list. Tracks with
the same play count must keep their original order (stability).
"""

import random

# Counts comparisons so the program can show how much work each sort does.
# Reset to 0 before each run.
COMPARISONS = {"count": 0}


def _key_value(item, key):
    # If a key function is given (for example, to sort tracks by play count),
    # compare using that value; otherwise compare the item itself.
    return key(item) if key else item


def bubble_sort(lst, key=None):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Work on a copy so the caller's original list is not changed
    result = lst.copy()
    n = len(result)

    # Outer loop: one pass per element. After each pass, the largest
    # remaining value has "bubbled" to the end, so it is in its final spot.
    for i in range(n - 1):
        swapped = False

        # Inner loop: compare each pair of neighbors. It stops at n - 1 - i
        # because the last i values are already sorted.
        for j in range(n - 1 - i):
            COMPARISONS["count"] += 1
            # Swap only when the left value is strictly greater. Equal values
            # are never swapped, which keeps the sort stable.
            if _key_value(result[j], key) > _key_value(result[j + 1], key):
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True

        # If a full pass made no swaps, the list is sorted. Stopping early
        # makes an already sorted list take one pass: O(n) best case.
        if not swapped:
            break

    # Average and worst case: about n * n / 2 comparisons, so O(n^2)
    return result


def merge_sort(lst, key=None):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Base case: a list of 0 or 1 items is already sorted.
    # Returning a copy keeps the original list unchanged.
    if len(lst) <= 1:
        return lst.copy()

    # Divide: split the list in half at the middle index
    mid = len(lst) // 2

    # Conquer: sort each half recursively. Each call trusts the smaller
    # calls to hand back a sorted half.
    left = merge_sort(lst[:mid], key)
    right = merge_sort(lst[mid:], key)

    # Combine: merge the two sorted halves into one sorted list.
    # Halving gives about log2(n) levels, and each level merges n items,
    # so merge sort is O(n log n) in the best, average, and worst case.
    return merge(left, right, key)


def merge(left, right, key=None):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    result = []
    i = 0  # position in the left list
    j = 0  # position in the right list

    # Compare the front values of each list and take the smaller one
    while i < len(left) and j < len(right):
        COMPARISONS["count"] += 1
        # Use <= so that on a tie the LEFT value goes first. The left half
        # came earlier in the original list, so this keeps the sort stable.
        if _key_value(left[i], key) <= _key_value(right[j], key):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # One list ran out. Everything left in the other list is already
    # sorted and larger, so append the remaining values as-is.
    result.extend(left[i:])
    result.extend(right[j:])

    # This extra list is why merge sort uses O(n) additional memory
    return result


def run_and_count(sort_function, data, key=None):
    """Helper: run a sort and return (sorted list, comparisons made)."""
    COMPARISONS["count"] = 0
    sorted_data = sort_function(data, key)
    return sorted_data, COMPARISONS["count"]


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")

    # 1. Play counts for 8 tracks in the library, in the order they were added
    play_counts = [342, 87, 1205, 56, 768, 431, 12, 999]

    # 2. Display the original list
    print(f"Original play counts:  {play_counts}")

    # 3-4. Sort the same list with both algorithms
    bubble_result, bubble_comps = run_and_count(bubble_sort, play_counts)
    merge_result, merge_comps = run_and_count(merge_sort, play_counts)

    # 5. Display labeled results
    print(f"Bubble Sort result:    {bubble_result} ({bubble_comps} comparisons)")
    print(f"Merge Sort result:     {merge_result} ({merge_comps} comparisons)")
    print(f"Original unchanged:    {play_counts}")
    print(
        f"Results match sorted(): {bubble_result == merge_result == sorted(play_counts)}"
    )

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")

    # 1-2. Track records (title, play count). Two pairs share a play count,
    #      which tests stability: tied tracks should keep their original order.
    tracks = [
        ("Clair de Lune", 540),
        ("Fur Elise", 210),
        ("Canon in D", 540),
        ("Gymnopedie No. 1", 95),
        ("Moonlight Sonata", 210),
        ("The Blue Danube", 730),
        ("Spring", 95),
    ]
    print("Original track order:")
    for title, plays in tracks:
        print(f"  {title}: {plays}")

    # 3. Sort by play count with both algorithms using a key function
    by_plays = lambda track: track[1]
    bubble_tracks, bubble_comps = run_and_count(bubble_sort, tracks, by_plays)
    merge_tracks, merge_comps = run_and_count(merge_sort, tracks, by_plays)

    # 4. Compare the results
    print(f"\nSorted by play count (Bubble Sort, {bubble_comps} comparisons):")
    for title, plays in bubble_tracks:
        print(f"  {title}: {plays}")
    print(
        f"Merge Sort produced the same order ({merge_comps} comparisons): "
        f"{bubble_tracks == merge_tracks}"
    )
    # Stability check: Clair de Lune was added before Canon in D, and both
    # have 540 plays, so it should still come first after sorting.
    print(
        "Stable (ties kept original order): "
        f"{bubble_tracks == sorted(tracks, key=by_plays)}"
    )

    # Scaling: count comparisons as the library grows. Doubling n should
    # roughly quadruple bubble sort's work but only slightly more than
    # double merge sort's work.
    print("\nScaling test (random play counts):")
    random.seed(7)  # fixed seed so the numbers are the same every run
    for n in [500, 1000, 2000]:
        data = [random.randint(0, 100000) for _ in range(n)]
        _, b = run_and_count(bubble_sort, data)
        _, m = run_and_count(merge_sort, data)
        print(
            f"  n = {n:>4}: Bubble Sort {b:>9,} comparisons | Merge Sort {m:>6,} comparisons"
        )

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Edge case 1: empty list. Bubble sort's loops never run, and merge
    # sort hits its base case right away. Both return [] without errors.
    print(f"Empty list:      Bubble {bubble_sort([])} | Merge {merge_sort([])}")

    # Edge case 2: single element. Already sorted by definition.
    print(f"Single element:  Bubble {bubble_sort([42])} | Merge {merge_sort([42])}")

    # Edge case 3: already sorted. Bubble sort's early exit stops after one
    # pass (n - 1 comparisons). Merge sort still splits and merges fully.
    already = list(range(1, 11))
    _, b = run_and_count(bubble_sort, already)
    _, m = run_and_count(merge_sort, already)
    print(f"Already sorted (10 items): Bubble {b} comparisons | Merge {m} comparisons")

    # Edge case 4: reverse sorted. This is bubble sort's worst case: every
    # pair is out of order, so it needs the full n(n-1)/2 comparisons.
    reverse = list(range(10, 0, -1))
    _, b = run_and_count(bubble_sort, reverse)
    _, m = run_and_count(merge_sort, reverse)
    print(f"Reverse sorted (10 items): Bubble {b} comparisons | Merge {m} comparisons")

    # Edge case 5: duplicate values. Equal values are never treated as out
    # of order, so both sorts keep all copies and nothing is lost.
    dupes = [5, 3, 5, 1, 3, 5]
    print(
        f"Duplicates {dupes}: Bubble {bubble_sort(dupes)} | Merge {merge_sort(dupes)}"
    )


if __name__ == "__main__":
    main()
