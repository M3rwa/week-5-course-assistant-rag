# Sorting Algorithms

## Bubble Sort
Bubble sort repeatedly walks through the list and swaps neighbouring elements that are in the wrong order. After each pass, the largest remaining element moves to its final place at the end.

Time complexity is O(n^2) in the average and worst case. It is simple to understand but too slow for large lists.

## Selection Sort
Selection sort finds the smallest element in the unsorted part and swaps it into the next position. It always takes O(n^2) time, even if the list is already sorted.

## Merge Sort
Merge sort uses divide and conquer:
1. Split the list into two halves.
2. Sort each half recursively.
3. Merge the two sorted halves into one sorted list.

Merge sort always takes O(n log n) time. It needs O(n) extra memory for merging, and it is stable: equal elements keep their original order.

## Quick Sort
Quick sort picks a pivot element and divides the list into elements smaller than the pivot and elements larger than it, then sorts each part recursively.

Its average time is O(n log n), but the worst case is O(n^2), which happens when the pivot is always the smallest or largest element. Choosing a random pivot makes the worst case unlikely.

## Comparing Sorting Algorithms
| Algorithm | Average | Worst | Extra memory |
| --- | --- | --- | --- |
| Bubble sort | O(n^2) | O(n^2) | O(1) |
| Selection sort | O(n^2) | O(n^2) | O(1) |
| Merge sort | O(n log n) | O(n log n) | O(n) |
| Quick sort | O(n log n) | O(n^2) | O(log n) |

Python's built-in `sorted()` uses Timsort, which is O(n log n).
