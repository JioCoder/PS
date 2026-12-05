def solution(record):
    answer = []
    nickname = {} # 유저 아이디 -> 최종 닉네임
    logs = [] # (유저 아이디, 동작)
    
    for r in record:
        parts = r.split()
        action, uid = parts[0], parts[1]
        
        if action == "Enter":
            nickname[uid] = parts[2]
            logs.append((uid, "님이 들어왔습니다."))
        elif action == "Leave":
            logs.append((uid, "님이 나갔습니다."))
            
        else:
            nickname[uid] = parts[2]
    
    for uid, msg in logs :
        answer.append(nickname[uid] + msg)
    
    return answer