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


if __name__ == "__main__":
    import random

    # 用例1：课本经典小样例，可手算核对
    # 1+2=3, 3+3=6, 4+5=9, 6+9=15 => WPL = 3+6+9+15 = 33
    classic = [5, 2, 3, 4, 1]
    print(huffman_wpl(classic))                          # 33
    print(classic)                                       # [5, 2, 3, 4, 1]（原列表未被修改）

    # 用例2：直接测试 pop_min，验证弹出的是最小值、且原列表被就地修改
    nums = [5, 3, 9, 1, 7, 3, 8, 2]
    print(pop_min(nums))                                 # 1
    print(nums)                                          # [5, 3, 9, 7, 3, 8, 2]

    # 用例3：大规模等权值，1024 = 2^10，哈夫曼树恰为满二叉树，
    # 理论 WPL = 1024 * 10 = 10240，用来校验大规模下结果是否仍然正确
    equal_weights = [1] * 1024
    print(huffman_wpl(equal_weights))                    # 10240
    print(len(equal_weights))                            # 1024

    # 用例4：10000 个随机权值（固定种子，结果可复现），考察 O(n^2) 的
    # pop_min 在较大数据量下是否仍能算对
    random.seed(2024)
    big_weights = [random.randint(1, 10000) for _ in range(10000)]
    print(len(big_weights), sum(big_weights))            # 10000 49832448
    print(huffman_wpl(big_weights))                      # 650241689

    # 用例5：极端偏斜分布（一半权值为 1，一半为 10^6），检查合并后期的
    # 大数比较与累加是否正确
    extreme_weights = [1] * 2500 + [10 ** 6] * 2500
    print(huffman_wpl(extreme_weights))                  # 28405058404
