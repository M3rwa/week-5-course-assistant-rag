# Stacks and Queues

## Stacks
A stack is a LIFO structure: Last In, First Out. The last element added is the first one removed, like a pile of plates.

Main operations:
- `push(x)`: add x to the top.
- `pop()`: remove and return the top element.
- `peek()`: look at the top element without removing it.

All three take O(1) time. In Python, a list can be used as a stack with `append()` and `pop()`.

Stacks are used for undo in text editors, the back button in browsers, checking balanced brackets, and the function call stack in recursion.

## Queues
A queue is a FIFO structure: First In, First Out. The first element added is the first one removed, like a line of people at a bank.

Main operations:
- `enqueue(x)`: add x to the back.
- `dequeue()`: remove and return the front element.

In Python, use `collections.deque` with `append()` and `popleft()`, both O(1). Using `list.pop(0)` is slow, because it shifts all the remaining elements: O(n).

Queues are used in printer jobs, task scheduling, and breadth-first search (BFS).

## Stack vs Queue
The difference is the order of removal. A stack removes the newest element first (LIFO). A queue removes the oldest element first (FIFO).
