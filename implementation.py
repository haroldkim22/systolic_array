import copy

m, n, k = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(m)]
B = [list(map(int, input().split())) for _ in range(n)]


# 위쪽 buffer 2*n-1개, 왼쪽 buffer 2*k-1개
# (저장된 val, right pass할 val, down pass할 val)
sys = [[[0, 0, 0] for _ in range(m+n+k+1)] for _ in range(m+n+k+1)]

for i in range(m):
    for j in range(n):
        sys[k+n+i][m+n-1-i-j] = [0, A[i][j], 0]

for i in range(n):
    for j in range(k):
        sys[k+n-1-i-j][m+n+j] = [0, 0, B[i][j]]

for i in range(1, m+n+k):
    for j in range(1, m+n+k):
        if (k+n <= i < k+n+m) and (m+n <= j < m+n+k):
            print(f"{sys[i][j][0]:4d}", end=' ')
        elif (0<=i<m+n) and (0<=j<n+k):
            print("   -", end=' ')
        else:
            print(f"{max(sys[i][j][1], sys[i][j][2]):4d}", end=' ')
    print()
print()


for t in range(m+n+k):
    oldsys = copy.deepcopy(sys)

    for i in range(1, m+n+k+1):
        for j in range(1, m+n+k+1):
            sys[i][j][1] = oldsys[i][j-1][1]
            sys[i][j][2] = oldsys[i-1][j][2]

    # PE 내부   
    for i in range(n+k, m+n+k+1):
        for j in range(m+n, m+n+k+1):    
            sys[i][j][0] += sys[i][j][1] * sys[i][j][2]

    for i in range(1, m+n+k):
        for j in range(1, m+n+k):
            if (k+n <= i < k+n+m) and (m+n <= j < m+n+k):
                print(f"{sys[i][j][0]:4d}", end=' ')
            elif (0<=i<m+n) and (0<=j<n+k):
                print("   -", end=' ')
            else:
                print(f"{max(sys[i][j][1], sys[i][j][2]):4d}", end=' ')
        print()
    print()



# 1. 그냥 이중for문 돌림 -> 행따로 열따로 새로고침되는 순서가 꼬임
    # range는 큰것부터 줄여야
    # for i in range(m+n+k-1, n+k-1, -1):
    #     for j in range(m+n+k-1, m+n-1, -1):
    #         sys[i][j][0] += sys[i][j-1][1] * sys[i-1][j][2]
    #         sys[i][j][1] = sys[i-1][j][1]
    #         sys[i][j][2] = sys[i][j-1][2]

# 2. 우상향하는 대각선을 아래에서부터 올리면서 함 -> 그래도 꼬임
    # for l in range(2 * (m + n + k-1), 1, -1):
    #     for i in range(m + n + k, 0, -1):
    #         j = l - i
    #         if 1 <= j <= m + n + k:
    #             # PE 내부
    #             if (n+k <= i < m+n+k)and(n+m <= j < m+n+k):
    #                 sys[i][j][0] += sys[i][j-1][1] * sys[i-1][j][2]
                
    #             sys[i][j][1] = sys[i][j-1][1]
    #             sys[i][j][2] = sys[i-1][j][2]

# 3. 그냥 shallowcopy 쓰기로 함
# 4. 추가적으로, [0, 0, 0]*n은 버그나니까 걍 리스트 컴프리헨션 씀