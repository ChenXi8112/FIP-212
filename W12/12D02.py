"""12D02-压缩代价"""

def pop_min(nums):
    min_index = 0
    for i in range(1, len(nums)):
        if nums[i] < nums[min_index]:
            min_index = i
    return nums.pop(min_index)

def huffman_wpl(weights):
    wpl = 0
    weights_copy = list(weights)
    while len(weights_copy) > 1:
        a = pop_min(weights_copy)
        b = pop_min(weights_copy)
        wpl += a + b
        weights_copy.append(a + b)
    return wpl
