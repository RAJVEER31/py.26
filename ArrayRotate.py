def rotate_array(arr, n):
    length = len(arr)
    n = n % length
    return arr[n:] + arr[:n]
print("Enter the elements of the array separated by spaces:")
arr = list(map(int, input().split()))
n = int(input("Enter the number of rotations: "))
rotated_arr = rotate_array(arr, n)
print("Rotated array:", rotated_arr)