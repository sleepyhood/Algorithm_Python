def solution(n, wires):
    # 그래프만 보면 유니온파인드인가 싶었으나, 아님
    # 루트가 1개 지울 때 마다, 각각 bfs나 dfs를 돌려서 그룹의 크기를 각각 계산
    # 나눠진 그룹의 차이의 최소값

    nodes = [[0 for j in range(n+1)] for i in range(n+1)]
    
    for a, b in wires:
        nodes[a][b] = 1
        nodes[b][a] = 1
    
    # for n in nodes:
    #     print(n)
    
    answer = n # 개수의 차이는 무조건 n 이하
    
    for a, b in wires:
        # 길을 끊고 bfs 돌리기
        nodes[a][b] = 0
        nodes[b][a] = 0
        
        mask = 0
        tmp = []
        for node in range(1, n+1):
            # node를 시작점으로 하여, bfs 시작    
            if mask & (1<<node):
                continue
                
            q =[node]
            size = 0
            
            while len(q):
                now = q[0]
                q.pop(0)
                size+=1
                mask = mask | (1<<now)
            
                for nxt in range(1, n+1):
                    if not nodes[now][nxt]: # 처음에 길 끊을 때 괜히 -1로 표기해서 삽질
                        continue
                    if mask & (1<<nxt):
                        continue
                    q.append(nxt)
                    
                    
            #print(f"{a}, {b}를 끊고, {node}기준: {size}")                    
            tmp.append(size)
        # 길 원상복귀
        nodes[a][b] = 1
        nodes[b][a] = 1
        
        answer = min(answer ,abs(tmp[0]-tmp[1]))
    return answer