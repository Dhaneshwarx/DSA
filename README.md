# DSA in Python

Learning Data Structures & Algorithms in Python, step by step, for AI / software engineering interviews.
Each topic folder has my own notes and implementations, with time and space complexity written in comments.

## Topics

| # | Topic | Files | Status |
|---|---|---|---|
| 01 | Big O (time & space complexity) | [01_big_o](01_big_o) | Done |
| 02 | Arrays | [02_arrays](02_arrays) | Done |
| 03 | Searching (linear, binary) | [03_searching](03_searching) | Done |
| 04 | Recursion | [04_recursion](04_recursion) | Done |
| 05 | Sorting (bubble, selection, insertion, merge, quick) | [05_sorting](05_sorting) | Done |
| 06 | Two pointers | [06_two_pointers](06_two_pointers) | Done |
| 07 | Hashing (hashmap from scratch) | [07_hashing](07_hashing) | Done |

## Sorting summary

| Algorithm | Best | Average | Worst | Space |
|---|---|---|---|---|
| Bubble sort | O(n)* | O(n^2) | O(n^2) | O(1) |
| Selection sort | O(n^2) | O(n^2) | O(n^2) | O(1) |
| Insertion sort | O(n) | O(n^2) | O(n^2) | O(1) |
| Merge sort | O(n log n) | O(n log n) | O(n log n) | O(n) |
| Quick sort | O(n log n) | O(n log n) | O(n^2) | O(log n) to O(n) |

*Bubble sort is O(n) in the best case only with an early-exit check (stop when a pass makes no swaps). My current version doesn't have it yet.

## Daily progress

See [progress.md](progress.md).
