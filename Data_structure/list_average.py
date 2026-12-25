nums = [91,72,33,4,25,69,47,89,37,95,63,49,93,45,99,190]
avg , sum , no_of_nums = 0 , 0 , 0

for idx in range(len(nums)):
    sum += nums[idx]
    no_of_nums += 1

avg = sum/no_of_nums
print(f"AVERAGE = {avg}")