class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        visited=set()
        res=1
        nei=collections.defaultdict(list)
        for word in wordList:
            for i in range(len(word)):
                pattern=word[:i]+'*'+word[i+1:]
                nei[pattern].append(word)
        visited.add(beginWord)
        queue=deque()
        queue.append(beginWord)
        while queue:
            for j in range(len(queue)):
                word=queue.popleft()
                if word==endWord:
                        return res
                for i in range(len(word)):
                    pattern=word[:i]+'*'+word[i+1:]
                    for neighword in nei[pattern]:
                        if neighword not in visited:
                            visited.add(neighword)
                            queue.append(neighword)
            res+=1
        return 0
                    
