"""Searching.py

Search algorithm implementations and step-based generators for
visualization. Generators yield simple dictionaries describing
each visualization step.

These functions use the custom data structures in `StackQueue.py`.
"""

from StackQueue import Deque, Stack, Queue


# ==================================================
# ARRAY SEARCHES (step-based, visualization friendly)
# ==================================================

def linear_search(arr, target):
    for i, v in enumerate(arr):
        yield {
            "type": "check",
            "index": i,
            "value": v,
            "found": v == target
        }
        if v == target:
            return {"found": True, "index": i}
    return {"found": False}


def binary_search(arr, target):
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        yield {
            "type": "check",
            "left": left,
            "right": right,
            "mid": mid,
            "value": arr[mid],
            "found": arr[mid] == target
        }

        if arr[mid] == target:
            return {"found": True, "index": mid}
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return {"found": False}


def ternary_search(arr, target):
    left, right = 0, len(arr) - 1

    while left <= right:
        m1 = left + (right - left) // 3
        m2 = right - (right - left) // 3

        if arr[m1] == target:
            yield {
                "type": "check",
                "m1": m1,
                "m2": m2,
                "values": (arr[m1], arr[m2]),
                "found": True,
                "index": m1
            }
            return {"found": True, "index": m1}
        elif arr[m2] == target:
            yield {
                "type": "check",
                "m1": m1,
                "m2": m2,
                "values": (arr[m1], arr[m2]),
                "found": True,
                "index": m2
            }
            return {"found": True, "index": m2}

        yield {
            "type": "check",
            "m1": m1,
            "m2": m2,
            "values": (arr[m1], arr[m2]),
            "found": False
        }

        if target < arr[m1]:
            right = m1 - 1
        elif target > arr[m2]:
            left = m2 + 1
        else:
            left = m1 + 1
            right = m2 - 1
    
    return {"found": False}


def jump_search(arr, target):
    n = len(arr)
    step = int(n ** 0.5)
    prev = 0

    while prev < n and arr[min(step, n) - 1] < target:
        yield {
            "type": "jump",
            "range": (prev, min(step, n) - 1)
        }
        prev = step
        step += int(n ** 0.5)

    for i in range(prev, min(step, n)):
        yield {
            "type": "check",
            "index": i,
            "value": arr[i],
            "found": arr[i] == target
        }
        if arr[i] == target:
            return {"found": True, "index": i}
    
    return {"found": False}


def exponential_search(arr, target):
    if not arr:
        return {"found": False}

    if arr[0] == target:
        yield {"type": "check", "index": 0, "value": arr[0], "found": True}
        return {"found": True, "index": 0}

    i = 1
    while i < len(arr) and arr[i] <= target:
        yield {"type": "bound", "index": i}
        i *= 2

    left = i // 2
    right = min(i, len(arr) - 1)

    while left <= right:
        mid = (left + right) // 2
        yield {
            "type": "check",
            "left": left,
            "right": right,
            "mid": mid,
            "value": arr[mid],
            "found": arr[mid] == target
        }

        if arr[mid] == target:
            return {"found": True, "index": mid}
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return {"found": False}


def interpolation_search(arr, target):
    low, high = 0, len(arr) - 1

    while low <= high and arr[low] <= target <= arr[high]:
        if low == high:
            yield {
                "type": "check",
                "index": low,
                "value": arr[low],
                "found": arr[low] == target
            }
            if arr[low] == target:
                return {"found": True, "index": low}
            return {"found": False}

        pos = low + int(
            ((high - low) / (arr[high] - arr[low])) * (target - arr[low])
        )

        yield {
            "type": "check",
            "index": pos,
            "value": arr[pos],
            "found": arr[pos] == target
        }

        if arr[pos] == target:
            return {"found": True, "index": pos}
        elif arr[pos] < target:
            low = pos + 1
        else:
            high = pos - 1
    
    return {"found": False}


# ==================================================
# GRAPH SEARCHES (STRICTLY custom Stack / Queue)
# ==================================================

def bfs(graph, start, target):
    q = Queue()
    visited = set()

    q.enqueue(start)
    visited.add(start)

    while q.length > 0:
        node = q.dequeue()

        yield {
            "type": "visit",
            "node": node,
            "found": node == target
        }

        if node == target:
            return {"found": True, "node": node}

        for n in graph.get(node, []):
            if n not in visited:
                visited.add(n)
                q.enqueue(n)
    
    return {"found": False}


def dfs(graph, start, target):
    s = Stack()
    visited = set()

    s.push(start)

    while s.length > 0:
        node = s.head.node
        s.head = s.head.left
        s.length -= 1

        if node in visited:
            continue

        visited.add(node)

        yield {
            "type": "visit",
            "node": node,
            "found": node == target
        }

        if node == target:
            return {"found": True, "node": node}

        # reverse keeps left-to-right traversal visually sane
        for n in reversed(graph.get(node, [])):
            if n not in visited:
                s.push(n)
    
    return {"found": False}