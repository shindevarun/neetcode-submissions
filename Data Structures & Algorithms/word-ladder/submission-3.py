# This just works out to a BFS but the difficult part is given the list of words, how do you convert it to a graph?
# The main idea is this: given a word, say "hit", you can replace only single letter to get next word
# so the pattern for hit can be "*it" or "h*t" or "hi*"
# So instead we can create adjacency list on patterns instead of the words. For "*it", it would map to ["hit,"sit", "bit"]
# for "h*t", it would map to ["hot", "hat"], etc for example. This is the graph! represented as an adjacency list
# So we will iterate through all words and add all possible patterns for each word to adj with the value being that word
# Then we can just do a BFS starting from the beginWord
# Inside BFS, we search level by level. Popleft is curr and if curr is the endWord, we return the count (res)
# if not, we need to  calculate all patterns for curr. For each pattern, we look up the neighbors in adj that match that pattern
# then for each of those neighbors, if that neighbor has not been visited already we add them to the visited set and the queue
# That's the BFS logic for this problem. after we are done with all this nested business, before we move on to processing the next
# level of words in the queue, we increment res which keeps count of the number of level from beginWord to endWord
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        adj = defaultdict(list)
        wordList.append(beginWord) # to ensure beginWord is part of graph

        for word in wordList:
            for i in range(len(beginWord)):
                pattern = word[:i] + "*" + word[i+1:]
                adj[pattern].append(word)

        visited = set()
        q = collections.deque()

        # start BFS from beginWord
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
