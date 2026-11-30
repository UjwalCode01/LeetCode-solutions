from collections import deque


class CBTInserter(object):

    def __init__(self, root):
        self.root = root
        self.queue = deque()
        bfs = deque([root])
        while bfs:
            node = bfs.popleft()
            if node.left:
                bfs.append(node.left)
            if node.right:
                bfs.append(node.right)
            if not node.left or not node.right:
                self.queue.append(node)

    def insert(self, v):
        parent = self.queue[0]
        new_node = TreeNode(v)
        if not parent.left:
            parent.left = new_node
        else:
            parent.right = new_node
            self.queue.popleft()
        self.queue.append(new_node)
        return parent.val

    def get_root(self):
        return self.root