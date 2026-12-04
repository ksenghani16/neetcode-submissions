class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        tasks=[[start,process,i] for i,(start,process) in enumerate(tasks)]
        tasks.sort()
        i=0
        n=len(tasks)
        result=[]
        heap=[]
        time=0
        while i<n or heap:
            if not heap and time<tasks[i][0]:
                time=tasks[i][0]
            while i<n and tasks[i][0]<=time:
                enque,process,index=tasks[i]
                heapq.heappush(heap,(process,index))
                i+=1
            process,index=heapq.heappop(heap)
            result.append(index)
            time+=process
        return result

        