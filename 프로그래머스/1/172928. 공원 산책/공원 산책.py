def solution(park, routes):
    h, w = len(park), len(park[0])
    
    # 1. 시작 위치 찾기
    
    for i in range(h):
        for j in range(w):
            if park[i][j] == 'S':
                x, y = i, j
    
    # 2. 방향별 이동량 (세로 x, 가로 y)
    
    move = {'N': (-1, 0), 'S': (1,0), 'W': (0,-1), 'E': (0,1)}
    
    # 3. 명령어 하나씩 처리
    
    for route in routes:
        d, n = route.split()
        n = int(n)
        dx, dy = move[d]
        
        nx, ny = x, y
        ok = True
        
        for _ in range(n):
            nx += dx
            ny += dy
            
            # 공원 밖이거나 장애물이면 이 명령은 무시
            if not (0 <= nx < h and 0 <= ny < w) or park[nx][ny] == 'X':
                ok = False
                
        if ok:
            x, y = nx, ny
            
    return [x,y]