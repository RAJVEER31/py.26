def reverse_in_groups(arr, n):
    length = len(arr)
    for i in range(0, length, n):
        arr[i:i+n] = reversed(arr[i:i+n])
    return arr

print("Enter the elements of the array separated by spaces:")
arr = list(map(int, input().split()))
n = int(input("Enter the group size: "))
print("Reversed array in groups:", reverse_in_groups(arr, n))