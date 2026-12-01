class Solution:
    def subarraysWithKDistinct(self, nums: list[int], k: int) -> int:
        def at_most(k):
            freq = {}
            left = 0
            result = 0

            for right in range(len(nums)):
                val = nums[right]
                freq[val] = freq.get(val, 0) + 1

                while len(freq) > k:
                    freq[nums[left]] -= 1
                    if freq[nums[left]] == 0:
                        del freq[nums[left]]
                    left += 1

                result += right - left + 1
            return result

        return at_most(k) - at_most(k - 1)