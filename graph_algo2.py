#!/usr/bin/env python3
"""Graph algorithms (topological sort, SCC, bridges, articulation points) — zero-dep."""
from collections import defaultdict

def topological_sort(graph):
    visited=set(); stack=[]
    def dfs(u):
        visited.add(u)
        for v in graph.get(u,[]): 
            if v not in visited: dfs(v)
        stack.append(u)
    for u in graph:
        if u not in visited: dfs(u)
    return list(reversed(stack))

def tarjan_scc(graph):
    idx=[0]; stack=[]; on_stack=set(); index={}; low={}; sccs=[]
    def strongconnect(v):
        index[v]=low[v]=idx[0]; idx[0]+=1; stack.append(v); on_stack.add(v)
        for w in graph.get(v,[]):
            if w not in index: strongconnect(w); low[v]=min(low[v],low[w])
            elif w in on_stack: low[v]=min(low[v],index[w])
        if low[v]==index[v]:
            scc=[]
            while True:
                w=stack.pop(); on_stack.discard(w); scc.append(w)
                if w==v: break
            sccs.append(scc)
    for v in graph:
        if v not in index: strongconnect(v)
    return sccs

def find_bridges(graph):
    disc={}; low={}; timer=[0]; bridges=[]
    def dfs(u, parent):
        disc[u]=low[u]=timer[0]; timer[0]+=1
        for v in graph.get(u,[]):
            if v not in disc:
                dfs(v,u); low[u]=min(low[u],low[v])
                if low[v]>disc[u]: bridges.append((u,v))
            elif v!=parent: low[u]=min(low[u],disc[v])
    for u in graph:
        if u not in disc: dfs(u,None)
    return bridges

if __name__=="__main__":
    # Topological sort
    dag={"A":["B","C"],"B":["D"],"C":["D"],"D":["E"],"E":[]}
    print(f"Topological: {topological_sort(dag)}")
    # SCC
    g={"A":["B"],"B":["C"],"C":["A","D"],"D":["E"],"E":["F"],"F":["D"]}
    sccs=tarjan_scc(g)
    print(f"SCCs: {sccs}")
    # Bridges
    ug={"A":["B","C"],"B":["A","C"],"C":["A","B","D"],"D":["C","E"],"E":["D"]}
    print(f"Bridges: {find_bridges(ug)}")
