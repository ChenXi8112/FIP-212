class BSTSet:
    """用二叉搜索树实现的集合：支持 add、in、len 和中序迭代。"""

    class TreeNode:
        def __init__(self, val):
            self.val = val
            self.left = None
            self.right = None

    def __init__(self):
        self.root = None
        self._size = 0                       # 结点个数，__len__ 直接返回

    # ---------------- 插入 ----------------

    def add(self, val):
        """插入 val；集合里已有 val 时不重复插入。"""
        self.root = self._insert(self.root, val)

    def _insert(self, node, val):
        """递归插入，返回插入后的子树根。"""
        if node is None:                     # Base Case：空位置，新建结点
            self._size += 1
            return self.TreeNode(val)
        if val < node.val:                   # 比根小，插入左子树
            node.left = self._insert(node.left, val)
        elif val > node.val:                 # 比根大，插入右子树
            node.right = self._insert(node.right, val)
        # val == node.val：已存在，直接返回，不插入重复值
        return node

    # ---------------- 查找 ----------------

    def __contains__(self, val):
        """支持 val in s。"""
        return self._contains(self.root, val)

    def _contains(self, node, val):
        if node is None:                     # Base Case：空树，没找到
            return False
        if val == node.val:                  # 找到了
            return True
        if val < node.val:                   # 比根小，去左子树找
            return self._contains(node.left, val)
        return self._contains(node.right, val)  # 比根大，去右子树找

    # ---------------- 中序遍历 ----------------

    def __iter__(self):
        """支持 for x in s，按中序（升序）产出结点值。"""
        yield from self._inorder(self.root)

    def _inorder(self, node):
        if node is None:                     # Base Case：空树
            return
        yield from self._inorder(node.left)  # 左
        yield node.val                       # 根
        yield from self._inorder(node.right)  # 右

    # ---------------- 长度 ----------------

    def __len__(self):
        """支持 len(s)，返回结点个数。"""
        return self._size


if __name__ == "__main__":
    # 项目 B 验证清单
    s = BSTSet()
    for value in [50, 30, 70, 20, 40]:
        s.add(value)

    print("30 in s:", 30 in s)               # 期望 True
    print("99 in s:", 99 in s)               # 期望 False
    print("list(s):", list(s))               # 期望 [20, 30, 40, 50, 70]
    print("len(s):", len(s))                 # 期望 5

    s.add(30)                                # 重复插入
    print("重复 add(30) 后 len(s):", len(s))  # 期望仍是 5
