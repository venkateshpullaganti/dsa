"""
Given an array of integers nums of unique elements. Return all possible subsets (power set) of the array.

Do not include the duplicates in the answer.

Example 1:
Input : nums = [1, 2, 3]

Output : [ [ ] , [1] , [2] , [1, 2] , [3] , [1, 3] , [2, 3] , [1, 2 ,3] ]

"""

class OptimalSolution:
    def backtrack(self, idx, n,nums, current, ans):
        """
        At every element we take choice whether to add it or don't add it. And we explore each choice recursively. 
        Once both the choices explored we undo that step by removing the element (current.pop())


        Time Complexity O(2^N): Each element in the array has two choices: 
        either to be included in a subset or not, leading to 2^n possible subsets.

        
        Space Complexity O(N * 2^N): We generate 2^n subsets, and each subset can have up to n elements.
          Additionally, the recursion stack can go up to a depth of n.
        
        """

        if idx == n:
            ans.append(current[:])
            return
        
        self.backtrack(idx+1, n,nums,  current, ans)

        current.append(nums[idx])
        self.backtrack(idx+1, n, nums, current, ans)

        current.pop()
        

    def powerSet(self, nums):
        current = []
        ans = []
        self.backtrack(0, len(nums),nums,  current, ans)
        print(ans)
        return ans


class Solution:
    def backtrack(self, index, n, nums, current, ans):
        # Base case: if the index reaches the length of the array,
        # add the current subset to the answer list
        if index == n:
            ans.append(current[:])  # Add a copy of the current list
            return
        
        # Recursive case: Exclude the current element and move to the next element
        self.backtrack(index + 1, n, nums, current, ans)
        
        # Include the current element in the subset and move to the next element
        current.append(nums[index])
        self.backtrack(index + 1, n, nums, current, ans)
        
        # Backtrack: remove the last added element to explore other subsets
        current.pop()

    def powerSet(self, nums):
        ans = []  # List to store all subsets
        current = []  # Temporary list to store the current subset
        self.backtrack(0, len(nums), nums, current, ans)  # Start the recursive process
        return ans  # Return the list of all subsets

# Main method to test the code
if __name__ == "__main__":
    sol = Solution()
    nums = [1, 2, 3]
    print(sol.powerSet(nums))  # Expected output: [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]