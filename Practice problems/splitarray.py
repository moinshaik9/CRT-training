n = int(input())
nums = list(map(int, input().split()))
k = int(input())

low = max(nums)
high = sum(nums)

while low < high:
    mid = (low + high) // 2

    count = 1
    curr_sum = 0

    for num in nums:
        if curr_sum + num > mid:
            count += 1
            curr_sum = num
        else:
            curr_sum += num

    if count <= k:
        high = mid
    else:
        low = mid + 1

print(low)