import heapq
'''
6 7 800
622 411 201 555 755 82s
'''
n, m, l = map(int, input().split())
if n == 0:
    # lst = [1, l]
    diff = [l-1]
else:
    lst = list(map(int, input().split()))
    lst.sort()

    diff = [lst[0] - 1]
    # 구간이 긴 곳부터 휴게소를 세워야 한다
    # 이 때, 원래 있는 휴게소는 제외해야 하므로, -1 을 더 해줘야 한다.
    for i in range(1, n):
        diff.append(lst[i] - lst[i - 1] - 1)
    diff.append(l - lst[n - 1] - 1)



# print(diff)
lft, rgt = 1, l-1
while lft < rgt:
    mid = (lft+rgt)//2

    # 현재 mid로 몇 개까지 휴게소 채우는지 세기
    tmp = 0
    for e in diff:
        tmp += e // mid

    if tmp > m:   # 휴게소가 적거나 같으면 -> 구간을 더 쪼개기
        lft = mid + 1
    else:   # 구간 개수가 m 이하 -> 그 중의 최소값
        rgt = mid
print(rgt)
