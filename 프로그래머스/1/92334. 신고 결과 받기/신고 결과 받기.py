def solution(id_list, report, k):
    
    # 1. 같은 유저가 같은 유저를 여러 번 신고해도 1번으로 처리 -> 중복 제거
    
    report = set(report)
    
    # 2. 누가 누구를 신고했는지, 각 유저가 몇 번 신고당했는지 기록
    
    reported_by = {user: [] for user in id_list} # 신고한 사람 -> 신고한 대상 목록
    count = {user: 0 for user in id_list}
    
    for r in report:
        reporter, target = r.split()
        reported_by[reporter].append(target)
        count[target] += 1
        
    # 3. 각 유저가 신고한 대상 중 k번 이상 신고당해 정지된 사람 수 = 받을 메일 수
    answer = []
    for user in id_list:
        mails = sum(1 for target in reported_by[user] if count[target] >= k)
        answer.append(mails)
                    
    return answer