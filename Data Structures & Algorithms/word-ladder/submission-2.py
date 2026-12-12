class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        adj = defaultdict(list)
        wordList.append(beginWord)

        for word in wordList:
            for i in range(len(beginWord)):
                pattern = word[:i] + "*" + word[i+1:]
                adj[pattern].append(word)

        visited = set()
        q = collections.deque()

        visited.add(beginWord)
        q.append(beginWord)

        res = 1

        while q:
            qLen = len(q)

            for i in range(qLen):
                curr = q.popleft()
                if curr == endWord:
                    return res

                for j in range(len(curr)):
                    pattern = curr[:j] + "*" + curr[j+1:]
                    for neighbor in adj[pattern]:
                        if neighbor not in visited:
                            q.append(neighbor)
                            visited.add(neighbor)

            res += 1


        return 0
