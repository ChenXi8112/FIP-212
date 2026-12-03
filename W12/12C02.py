"""12C02-只看父子"""

def is_min_heap(arr):
    return _check_child(arr, 0)

def _check_child(arr, root):
    if root >= len(arr):
        return True
    if root*2+1 < len(arr) and arr[root] > arr[root*2+1]:
        return False
    if root*2+2 < len(arr) and arr[root] > arr[root*2+2]:
        return False
    return _check_child(arr, root*2+1) and _check_child(arr, root*2+2)
