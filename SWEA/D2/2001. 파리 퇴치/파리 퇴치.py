T = int(input())
for tc in range(1, T+1):
    N, M = map(int, input().split())
    arr = [list(map(int, input().split())) for _ in range(N)]
    answer = 0
    
    for i in range(N - M + 1):
        for j in range(N - M + 1):
            total = 0
            for x in range(i, i+M):
                for y in range(j, j+M):
                    total += arr[x][y]
            answer = max(answer, total)
    print(f"#{tc} {answer}")