class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        adjList = {}
        visit = set()

        def dfs(crs):
            if crs in visit:
                return False
            
            if adjList[crs] == []:
                return True
            
            visit.add(crs)

            for new_crs in adjList[crs]:
                if (dfs(new_crs) == False):
                    return False
            
            visit.remove(crs)
            adjList[crs] = []
            return True


        for crs in range(numCourses):
            adjList[crs] = []
        
        for crs, pre in prerequisites:
            adjList[crs].append(pre)
        
        for crs in range(numCourses):
            if (dfs(crs) == False):
                return False
        
        return True