from typing import List

class Solution:
    # 时间复杂度是 O(n)
    def longestConsecutive(self, nums: List[int]) -> int:
        long_str = 0
        new_nums = set(nums)
        # 每个数都判断一次这个数是不是连续序列的开头那个数。
        # 就是用哈希表查找这个数前面一个数是否存在，即num - 1 在序列中是否存在。存在那这个数肯定不是开头，直接跳过。
        # 因此只需要对每个开头的数进行循环，直到这个序列不再连续
        for num in new_nums:
            if num-1 not in new_nums:
                current_num = num
                current_str = 1

                while current_num+1 in new_nums:
                    current_num += 1
                    current_str += 1

                long_str = max(long_str, current_str)

        return long_str


nums = [100,4,200,1,3,2]
print(Solution().longestConsecutive(nums))

nums = [0,3,7,2,5,8,4,6,0,1]
print(Solution().longestConsecutive(nums))
