def find_peak_element(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if nums[mid] > nums[mid + 1]:
            right = mid
        else:
            left = mid + 1
    return left 

nums = list(map(int, input("Enter array elements separated by space: ").split()))

peak_index = find_peak_element(nums)
print("Peak element index:", peak_index)
print("Peak element value:", nums[peak_index])
