"""
Given a binary array nums and an integer goal. Return the number of non-empty subarrays with a sum goal.

A subarray is a continuous part of the array.

Example 1:
Input : nums = [1, 1, 0, 1, 0, 0, 1] , goal = 3

Output : 4

Explanation : The subarray with sum 3 are

[1, 1, 0, 1]

[1, 1, 0, 1, 0]

[1, 1, 0, 1, 0, 0]

[1, 0, 1, 0, 0, 1].

"""


class OptimalSolution:
    def numSubarraysWithSum(self, nums, goal):
        def get_count_for_lessthan_goal(nums, goal):
            if goal < 0:
                return 0

            l,r,s = 0,0,0
            cnt = 0
            while r < len(nums):
                s += nums[r]

                while s > goal:
                    s-=nums[l]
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
    subarrays with sum equal to `goal` """
    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:
        """ Calculate the number of subarrays with 
        sum exactly equal to `goal` by using the 
        difference between subarrays with sum less
        than or equal to `goal` and those with sum
        less than or equal to `goal-1` """
        return self.numSubarraysWithSumLessEqualToGoal(nums, goal) - self.numSubarraysWithSumLessEqualToGoal(nums, goal - 1)
    
    """ Helper function to find the number of 
    subarrays with sum less than or equal to `goal` """
    def numSubarraysWithSumLessEqualToGoal(self, nums: List[int], goal: int) -> int:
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
            sum_val += nums[r]
            
            """ Shrink the window from the left
            side if the sum exceeds `goal` """
            while sum_val > goal:
                sum_val -= nums[l]
                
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
    nums = [1, 0, 0, 1, 1, 0]
    goal = 2
    
    # Create an instance of Solution class
    sol = Solution()
    
    ans = sol.numSubarraysWithSum(nums, goal)
    
    # Print the result
    print(f"Number of substrings with sum \"{goal}\" is: {ans}")