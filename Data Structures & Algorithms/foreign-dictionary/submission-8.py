class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        def topo(ch):
            vis.add(ch)
            pathvis.add(ch)
            
            for nbr in adj[ch]:
                if nbr not in vis:
                    if not topo(nbr):
                        return False
                elif nbr in pathvis:
                    return False
                    
            pathvis.remove(ch)
            stack.append(ch)
            return True
        
        adj=defaultdict(list)
        
        N = len(words)
        for i in range(N-1):
            s1=words[i]
            s2=words[i+1]
            
            n=len(s1) 
            m=len(s2)
            if n>m and s1[:m]==s2[:m]:return ""
            
            for j in range(n):
                if s1[j]!=s2[j]:
                    adj[s1[j]].append(s2[j])
                    break
                
        
        vis=set()
        pathvis=set()
        stack=[]
        chars = set(''.join(words))
        # print(adj)
        
        for ch in chars:
            if ch not in vis:
                if not topo(ch):
                    return ""
        
        return "".join(stack[::-1])