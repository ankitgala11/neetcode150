from collections import defaultdict

class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:

        graph = defaultdict(list)

        for src, dst in tickets:
            graph[src].append(dst)

        for src in graph:
            graph[src].sort(reverse=True)

        ans = []

        def dfs(src):

            while graph[src]:
                nei = graph[src].pop()
                dfs(nei)

            ans.append(src)

        dfs("JFK")

        return ans[::-1]

#         DFS traversal and backtracking
# 1. JFK → ATL
   
#    Take the lexicographically smaller destination.
# 2. ATL → JFK
   
#    Continue using the available ticket.
# 3. JFK → SFO
# 4. SFO → ATL
# 5. ATL → SFO
# 6. SFO has no outgoing tickets
   
#    Add SFO to the answer.
# Backtracking result
# SFO → ATL → SFO → JFK → ATL → JFK


# Reverse it:
# Final itinerary