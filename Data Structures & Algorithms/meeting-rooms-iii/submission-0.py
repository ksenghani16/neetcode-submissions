class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        meetings.sort()
        occupied=[]
        available=list(range(n))
        heapq.heapify(available)
        count=[0]*n
        for start,end in meetings:
            while occupied and occupied[0][0]<=start:
                endTime,room=heapq.heappop(occupied)
                heapq.heappush(available,room)
            if available:
                room=heapq.heappop(available)
                heapq.heappush(occupied,(end,room))
            else:
                endTime,room=heapq.heappop(occupied)
                newEndTime=endTime+(end-start)
                heapq.heappush(occupied,(newEndTime,room))
            count[room]+=1
        return count.index(max(count))

