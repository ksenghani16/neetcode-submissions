class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        heap=[]
        passengers=0
        trips.sort(key=lambda x:x[1])
        for num_passenger,start,end in trips:
            while heap and heap[0][0]<=start:
                old_end,old_passenger=heapq.heappop(heap)
                passengers-=old_passenger
            passengers+=num_passenger
            if passengers>capacity:
                return False
            heapq.heappush(heap,(end,num_passenger))
        return True
