class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj_list=[[] for _ in range(numCourses)]
        visited=[0]*(numCourses)
        path_visited=[0]*(numCourses)
        result=[]
        for a,b in prerequisites:
            adj_list[a].append(b)
        for node in range(numCourses):
            if visited[node]==0:
                ans=self.dfs(node,visited,path_visited,adj_list,result)
                if ans==False:
                    return []
            elif path_visited[node]==1:
                return []
        return result
        
    def dfs(self,node,visited,path_visited,adj_list,result):
        visited[node]=1
        path_visited[node]=1
        for adj_node in adj_list[node]:
            if visited[adj_node]==0:
                x=self.dfs(adj_node,visited,path_visited,adj_list,result)
                if x==False:
                    return False
            elif path_visited[adj_node]==1:
                return False
        result.append(node)
        path_visited[node]=0
        return result 
        