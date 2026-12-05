def solution(today, terms, privacies):
    def to_days(date):
        y, m, d = map(int, date.split('.'))
        return y * 12 * 28 + m * 28 +d
    
    t = to_days(today)
    
    # 약관 종류 -> 유효기간(달)
    term = {}
    for x in terms:
        k, v = x.split()
        term[k] = int(v)

    answer = []
    for i, p in enumerate(privacies, 1):
        date, k = p.split()
        if to_days(date) + term[k] * 28 <= t:
            answer.append(i)  
    return answer