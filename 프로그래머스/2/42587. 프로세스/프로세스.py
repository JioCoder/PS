from collections import deque
def solution(priorities, location):
    answer = 0
    queue = deque((p, i) for i, p in enumerate(priorities))
    while queue:
        cur = queue.popleft()
        if any(cur[0] < q[0] for q in queue):
            queue.append(cur)
        else:
            answer += 1
            if cur[1] == location:
                return answer