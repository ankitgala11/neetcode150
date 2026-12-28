# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return ""
        ans = []
        def dfs(root):
            if not root:
                ans.append("#")
                return
            
            ans.append(str(root.val))
            dfs(root.left)
            dfs(root.right)
        
        dfs(root)
        return ",".join(ans)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None
        arr = data.split(",")
        n = len(arr)
        i = 0
        def construct():
            nonlocal i

            if i >= n or arr[i]=="#":
                return None
            
            root = TreeNode(int(arr[i]))
            i+=1
            root.left = construct()
            i+=1
            root.right = construct()

            return root
        
        return construct()


