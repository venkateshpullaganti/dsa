"""
Given a binary array nums and an integer k, flip at most k 0's.

Return the maximum number of consecutive 1's after performing the flipping operation.


"""

class BruteSolution:
    def longestOnes(self, nums, k):
        """
        Idea is to find all the sub strings that have zeros less than k.
        If less than k zeros, we compare and save the sub string.


        Time: O(n^2), square complexity
        Space: O(1)
        """
        n = len(nums)

        m = 0

        i = 0
        for i in range(n):
            zeros = 0
            for j in range(i, n):
                if nums[j] == 0:
                    zeros += 1

                if zeros > k:
                    break
                m = max(m, j-i+1)
        return m


class BetterSolution:
    """
    Use sliding window, when the zeros count > k, then move the left pointer till the zeros are back to < k.
    Time Complexity:O(2N), where N is the size of the array. The outer and the inner loop is running for N times each. 
    The outer loop runs N time, but the inner loop runs at most in worst case N times. 
    Space Complexity: O(1) as no extra space is being used.
    """
    def longestOnes(self, nums, k):
        n = len(nums)

        l = r = 0
        m = 0
        zeros = 0

        while r < n:
            if nums[r] == 0:
                zeros += 1

            while zeros > k:
                if nums[l] == 0:
                    zeros-=1
                l+=1
            current_len = r-l+1
            m = max(m, current_len)
            r += 1
        return m
            

class OptimalSolution:
    """
    The main aim is to eliminate that inner loop so that time complexity is linear O(N). 
    For this what we do is when the zeros > k, we just move the left pointer to 1 place and continue but we will not save len until zeros < k. 
    We skip saving length when the zeros > k and move go ahead to increase the r. Basically it is like freezing the max window size.
    Time Complexity:O(N), where N is the size of the array. As for every element , the loop run N times.
    Space Complexity: O(1) as no extra space is being used.
    """
    def longestOnes(self, nums, k):
        n = len(nums)

        l = r = 0
        m = 0
        zeros = 0

        while r < n:
            if nums[r] == 0:
                zeros += 1

            if zeros > k:
                if nums[l] == 0:
                    zeros-=1
                l+=1

            if zeros <= k:
                current_len = r-l+1
                m = max(m, current_len)
            r += 1
        return m
            


class Solution:
    """ Function to find the length of the
    longest substring with at most k zeros """
    def longestOnes(self, nums, k):
        
        # Length of the input array
        n = len(nums)
        
        # Pointers for sliding window approach
        l, r = 0, 0
        
        """ Variables to count zeros
        and store maximum length """
        zeros, maxLen = 0, 0
               
        """ Iterate through the array 
        using sliding window approach """
        while r < n:
            
            if nums[r] == 0:
                zeros += 1
            
            if zeros > k:
                if nums[l] == 0:
                    
                    """ Decrement zeros count
                    when moving left pointer """
                    zeros -= 1 
                l += 1
            
            if zeros <= k:
                """ Calculate the length 
                of current substring """
                length = r - l + 1
            
                """ Update maxLen if the current
                substring length is greater """
                maxLen = max(maxLen, length)
            
            r += 1  
        
        # Return the maximum length
        return maxLen

if __name__ == "__main__":
    input_nums = [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0]
    k = 2  
    
    # Create an instance of Solution class
    sol = Solution()
    
    length = sol.longestOnes(input_nums, k)
    
    # Print the result
    print(f"Length of longest substring with at most {k} zeros: {length}")