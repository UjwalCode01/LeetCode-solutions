class TrieNode(object):
    def __init__(self):
        self.children = {}
        self.is_end = False


class StreamChecker(object):
    def __init__(self, words):
        self.root = TrieNode()
        self.stream = []
        self.max_len = 0

        for word in words:
            self.max_len = max(self.max_len, len(word))
            node = self.root
            for ch in reversed(word):
                if ch not in node.children:
                    node.children[ch] = TrieNode()
                node = node.children[ch]
            node.is_end = True

    def query(self, letter):
        self.stream.append(letter)
        node = self.root

        # Traverse backwards up to max_len characters
        steps = min(len(self.stream), self.max_len)
        for i in range(1, steps + 1):
            ch = self.stream[-i]
            if ch not in node.children:
                return False
            node = node.children[ch]
            if node.is_end:
                return True

        return False