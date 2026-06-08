import random

def find_kth_largest(nums, k):
    target = len(nums) - k

    def quickselect(left, right):
        pivot_index = random.randint(left, right)
        pivot = nums[pivot_index]

        nums[pivot_index], nums [right] = nums[right], nums[pivot_index]

        store_index = left
        for i in range(left, right):
            if nums[i] < pivot:
                nums[store_index], nums[i] = nums[i], nums[store_index]
                store_index +=1

            nums[store_index], nums[right] = nums[right], nums[store_index]

            if store_index == target:
                return nums[store_index]
            elif store_index < target:
                return quickselect(store_index + 1, right)
            else:
                return quickselect(left, store_index - 1)

    return quickselect(0, len(nums) - 1)

nums = list(map(int, input("Enter array elements separated by space: ").split()))
k = int(input())

print(find_kth_largest(nums, k))