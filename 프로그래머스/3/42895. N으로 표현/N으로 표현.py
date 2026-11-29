
    # 1 ~ N*number 까지도 고려되어야 한다.
    
    # 1. N, NN, NNN 은 1,2,3 번씩 사용하여 만들 수 있다.
    # 2. N**2, N**3 또한 1,2,3번 사용하여 만든다.
    # 5*5+5*5-5
    
    # 1. 덧셈으로만 구성
    # 2. 뺄셈으로만 구성
    # 3. 곱셈으로만 구성
    # 4. 나누기로만 구성
    
    
    # 작은 숫자로만 사직연산이 아닌, 60/5 -> 12 처럼 공배수나 N을 이용한 큰 숫자가 필요할수도 있다.

def combi(s1, s2):
    res = set()
    for e1 in s1:
        for e2 in s2:
            res.add(e1+e2)
            res.add(e1*e2)
            res.add(e2-e1)
            res.add(e1-e2)
            if e1!=0:
                res.add(int(e2/e1))
            if e2!=0:
                res.add(int(e1/e2))
            
    return res

        
def solution(N, number):
    answer = 0
    
    # dp[n] = N으로 n을 만들 수 있는 최소한의 횟수
    # 가 아닌, dp[사용횟수] = {나오는 숫자들}
    
    dp = [set() for _ in range(9)]
    tmp=0
    
    for i in range(1, 9):
        # 각각 dp[i] 에는 N**i와 N*(10**i)이 추가될 수 있다.
        dp[i].add(N**i)
        tmp*=10
        tmp+=N
        dp[i].add(tmp)
        
    dp[2].add(N-N)
    dp[2].add(N//N)        
    dp[2].add(N+N)        
    dp[2].add(N*N) 
    
    for i in range(3, 9):
        # 사용횟수 = j + 사용횟수-j
        for j in range(1, i):
            tmp = combi(dp[j], dp[i-j])
        
            dp[i].update(tmp)
            
    #print(dp)
    
    for i in range(1, 9):
        for e in dp[i]:
            if e == number:
                return i
    
    return -1