"""
Given an array nums and an integer k. An array is called nice if and only if it contains k odd numbers. Find the number of nice subarrays in the given array nums.

A subarray is continuous part of the array.

Example 1:
Input : nums = [1, 1, 2, 1, 1] , k = 3

Output : 2

Explanation : The subarrays with three odd numbers are

[1, 1, 2, 1]

[1, 2, 1, 1]


"""


class OptimalSolution:
    def numberOfOddSubarrays(self, nums, goal):
        """
        Basically we convert this to the binary array type of problem and count for the odd numbers.
        We use the s += nums[r]%2 instead of s += nums[r] which will add 1 if odd or 0 if event.
        """
        def get_count_for_lessthan_goal(nums, goal):
            if goal < 0:
                return 0

            l,r,s = 0,0,0
            cnt = 0
            while r < len(nums):
                s += nums[r]%2

                while s > goal:
                    s-=nums[l]%2
                    l += 1
                cnt += r-l+1
                r+=1
            return cnt
        cnt_lessthan_goal = get_count_for_lessthan_goal(nums, goal)
        cnt_lessthan_goal_1 = get_count_for_lessthan_goal(nums, goal-1)

        return cnt_lessthan_goal - cnt_lessthan_goal_1



from typing import List

class Solution:
    """ Function to find the number of 
    nice subarrays with k odd numbers` """
    def numberOfOddSubarrays(self, nums: List[int], k: int) -> int:
        """ Calculate the number of subarrays with 
        sum exactly equal to `k` by using the 
        difference between subarrays with sum less
        than or equal to `k` and those with sum
        less than or equal to `k-1` """
        return self.helper(nums, k) - self.helper(nums, k - 1)
    
    """ Helper function to find the number of 
    subarrays with sum less than or equal to `goal` """
    def helper(self, nums: List[int], goal: int) -> int:
        """ If goal is negative, there 
        can't be any valid subarray sum """
        if goal < 0:
            return 0
        
        # Pointers to maintain the current window
        l, r = 0, 0 
        
        """ Variable to track the current
        sum of elements in the window"""
        sum_val = 0     
        
        # Variable to count the number of subarrays
        count = 0   
        
        # Iterate through the array 
        while r < len(nums):
            sum_val += nums[r] % 2
            
            """ Shrink the window from the left
            side if the sum exceeds `goal` """
            while sum_val > goal:
                sum_val -= nums[l] % 2
                
                # Move the left pointer `l` forward
                l += 1
            
            """ Count all subarrays ending at
            `r` that satisfy the sum condition """
            count += (r - l + 1)
            
            # Move the right pointer `r` forward 
            r += 1 
        
        # Return the total count of subarrays
        return count

# Example usage:
if __name__ == "__main__":
    nums = [1, 1, 2, 1, 1]
    k = 1
    
    # Create an instance of Solution class
    sol = Solution()
    
    ans = sol.numberOfOddSubarrays(nums, k)
    
    # Print the result
    print(f"Number of nice subarrays with \"{k}\" odd numbers is: {ans}")