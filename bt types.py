'''class TreeNode:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None

def create_btree(arr, i, n):
    if i > n:
        return None
    
    root = TreeNode(arr[i - 1])
    root.left = create_btree(arr, 2 * i, n)
    root.right = create_btree(arr, 2 * i + 1, n)
    
    return root

arr = [3, 4, 5, 6, 7, 8, 9, 0]
binary_tree = create_btree(arr, 1, len(arr))
print(binary_tree)'''

'''class TreeNode:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None

    @staticmethod
    def create_btree(arr, i, n):
        if i > n:
            return None
        
        root = TreeNode(arr[i - 1])
        root.left = TreeNode.create_btree(arr, 2 * i, n)
        root.right = TreeNode.create_btree(arr, 2 * i + 1, n)
        
        return root

arr = [3, 4, 5, 6, 7, 8, 9, 0]
binary_tree = TreeNode.create_btree(arr, 1, len(arr))
print(binary_tree)'''


class TreeNode:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None

    def create_btree(self, arr, i, n):
        if i > n:
            return None
        
        self.data = arr[i - 1]
        self.left = TreeNode(0).create_btree(arr, 2 * i, n)
        self.right = TreeNode(0).create_btree(arr, 2 * i + 1, n)
        
        return self

arr = [3, 4, 5, 6, 7, 8, 9, 0]
binary_tree = TreeNode(0).create_btree(arr, 1, len(arr))
print(binary_tree)
