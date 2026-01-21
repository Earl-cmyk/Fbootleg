"""StackQueue.py

Simple linked-node implementations for `Stack`, `Queue`, and `Deque`.
These lightweight structures are used by the visualization and search
implementations elsewhere in the project.
"""

class Node:
    def __init__(self, data):
        self.node = data
        self.left = None
        self.right = None

class Stack:
    def __init__(self):
        self.head = None
        self.length = 0

    def push(self, data):
        n = Node(data)
        n.left = self.head
        self.head = n
        self.length += 1

    def to_list(self):
        items = []
        cur = self.head
        while cur:
            items.append(cur.node)
            cur = cur.left
        return items


class Queue:
    """Linked-list based queue used only locally in some actions."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def enqueue(self, data):
        n = Node(data)
        if not self.head:
            self.head = n
            self.tail = n
        else:
            self.tail.right = n
            self.tail = n
        self.length += 1

    def dequeue(self):
        if self.length == 0:
            return None
        n = self.head
        self.head = self.head.right
        self.length -= 1
        return n.node

class Deque:
    def __init__(self):
        self.front = None
        self.rear = None
        self.length = 0

    def is_empty(self):
        return self.length == 0

    def enqueue_front(self, data):
        n = Node(data)
        if self.is_empty():
            self.front = self.rear = n
        else:
            n.right = self.front
            self.front.left = n
            self.front = n
        self.length += 1

    def dequeue_front(self):
        if self.is_empty():
            return None
        n = self.front
        self.front = n.right
        if self.front:
            self.front.left = None
        else:
            self.rear = None
        self.length -= 1
        return n.node

    def enqueue_rear(self, data):
        n = Node(data)
        if self.is_empty():
            self.front = self.rear = n
        else:
            self.rear.right = n
            n.left = self.rear
            self.rear = n
        self.length += 1

    def dequeue_rear(self):
        if self.is_empty():
            return None
        n = self.rear
        self.rear = n.left
        if self.rear:
            self.rear.right = None
        else:
            self.front = None
        self.length -= 1
        return n.node

    def peek_front(self):
        return None if self.is_empty() else self.front.node

    def peek_rear(self):
        return None if self.is_empty() else self.rear.node

    def to_list(self):
        out = []
        cur = self.front
        while cur:
            out.append(cur.node)
            cur = cur.right
        return out
