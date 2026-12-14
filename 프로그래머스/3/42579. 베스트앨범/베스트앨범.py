def solution(genres, plays):
    answer = []
    total = {}   # 장르별 총 재생 수
    songs = {}   # 장르별 (재생 수, 고유 번호) 목록

    for i in range(len(genres)):
        g, p = genres[i], plays[i]
        total[g] = total.get(g, 0) + p
        songs.setdefault(g, []).append((p, i))

    for g in sorted(total, key=lambda x: total[x], reverse=True):
        top = sorted(songs[g], key=lambda x: (-x[0], x[1]))[:2]
        for p, i in top:
            answer.append(i)

    return answer