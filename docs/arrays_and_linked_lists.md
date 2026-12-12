# Arrays and Linked Lists

## Arrays
An array stores elements next to each other in memory. Each element can be reached directly by its index, so reading `arr[i]` takes O(1) time. In Python, the built-in `list` works like a dynamic array: it grows automatically when it is full.

Inserting or deleting an element in the middle of an array is slow, because all the elements after it must be shifted. This takes O(n) time. Adding an element at the end of a Python list is usually O(1).

## Linked Lists
A linked list is made of nodes. Each node stores a value and a reference (pointer) to the next node. The list keeps a reference to the first node, called the head.

To reach the i-th element, you must start at the head and follow the pointers one by one, so access by index takes O(n) time. Inserting or deleting a node is O(1) once you already have a reference to the node before it, because only the pointers change and no elements are shifted.

In a doubly linked list, each node also points to the previous node, so you can move in both directions.

## Array vs Linked List
Use an array when you need fast access by index and the data mostly grows at the end. Use a linked list when you insert and delete often in the middle of the data and rarely need access by index.

| Operation | Array | Linked list |
| --- | --- | --- |
| Access by index | O(1) | O(n) |
| Insert or delete in the middle | O(n) | O(1) with a reference to the node |
| Extra memory | none | one pointer per node |
