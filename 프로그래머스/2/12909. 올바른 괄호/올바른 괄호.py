def solution(s):
    count = 0
    
    for c in s:
        if c == '(':
            count += 1
            
        else:
            count -= 1
        if count < 0:
            return False
    
    return count == 0       # 끝까지 봤을 때 전부 닫혔으면 True
