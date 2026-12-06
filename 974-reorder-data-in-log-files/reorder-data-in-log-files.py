class Solution(object):
    def reorderLogFiles(self, logs):
        def sort_key(log):
            identifier, content = log.split(" ", 1)
            if content[0].isdigit():
                return (1,)
            return (0, content, identifier)

        return sorted(logs, key=sort_key)
        