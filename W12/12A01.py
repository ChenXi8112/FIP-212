"""12A01-分诊堆化"""

def sift_down(heap, i, n):
    smallest = i
    left = i * 2 + 1
    right = i * 2 + 2
    if left < n and heap[left] < heap[smallest]:
        smallest = left
    if right < n and heap[right] < heap[smallest]:
        smallest = right
    if smallest != i:
        heap[i], heap[smallest] = heap[smallest], heap[i]
        sift_down(heap, smallest, n)

def heapify(arr):
    a = list(arr)
    n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        sift_down(a, i, n)
    return a
