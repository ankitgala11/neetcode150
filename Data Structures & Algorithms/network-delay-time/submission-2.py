import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        adj = defaultdict(list)

        for u,v,t in times:
            adj[u].append((v,t))


        heap = []
        heapq.heappush(heap, (0,k))
        dis = [float("inf")]*(n+1)
        dis[0] = 0
        dis[k] = 0

        while heap:
            t, node = heapq.heappop(heap)
            if t > dis[node]:
                continue

            for nbr, t1 in adj[node]:
                if dis[nbr]>dis[node]+t1:
                    dis[nbr] = dis[node]+t1
                    heapq.heappush(heap, (dis[nbr],nbr))

        for i in range(1, n+1):
            if dis[i] == float('inf'):
                return -1
        print(dis)
        return max(dis)

        