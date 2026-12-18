def solution(answers):
    patterns = [
        [1, 2, 3, 4, 5],
        [2, 1, 2, 3, 2, 4, 2, 5],
        [3, 3, 1, 1, 2, 2, 4, 4, 5, 5],
    ]
    scores = [0, 0, 0] # 1, 2, 3의 맞힌 개수
    for i, ans in enumerate(answers):
        for j, pattern in enumerate(patterns):
            if pattern[i % len(pattern)] == ans:
                scores[j] += 1
                
    max_score = max(scores)
    answer = []
    for j, score in enumerate(scores):
        if score == max_score:
            answer.append(j + 1)
    return answer