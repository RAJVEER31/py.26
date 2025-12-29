def find_leaders(arr):
    leaders = []
    max_from_right = float('-inf')
    for num in reversed(arr):
        if num > max_from_right:
            leaders.append(num)
            max_from_right = num
    return list(reversed(leaders))
print("Enter the elements of the array separated by spaces:")
arr = list(map(int, input().split()))
leaders = find_leaders(arr)
print("Leaders in the array:", leaders) 