def solution(nums):
    kinds = len(set(nums))  # 폰켓몬 종류 수 (중복 제거)
    pick = len(nums) // 2
    return min(kinds, pick) # 둘 중 작은 값이 최대 종류 수