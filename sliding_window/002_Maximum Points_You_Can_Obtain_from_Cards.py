"""

Maximum Points You Can Obtain from Cards
Given N cards arranged in a row, each card has an associated score denoted by the cardScore array.

Choose exactly k cards. In each step, a card can be chosen either from the beginning or the end of the row.

The score is the sum of the scores of the chosen cards.

Return the maximum score that can be obtained.

"""

class MySolution:
    def maxScore(self, cardScore, k):
        """
        We will start from the left side picking all k elements sum, then 
        we will take one ele from right and compare the sum each time.
        
        Time Complexity:O(2*k). Where k is the size of the window.
        Space Complexity: As no additional space is used, so the Space Complexity is O(1)

        """
        n = len(cardScore)
        if n < k:
            return -1

        lsum = 0
        rsum = 0
        m = 0

        for ele in cardScore[:k]:
            lsum+=ele

        m = lsum

        i = k-1
        r = n-1
        while i >=0 :
            lsum -= cardScore[i]
            rsum += cardScore[r]

            m = max(m, lsum+rsum)
            i -= 1
            r -= 1
        return m



class Solution:
    """ Function to calculate the maximum
     score after picking k cards"""
    def maxScore(self, cardScore, k):
        lSum = 0
        rSum = 0
        maxSum = 0

        # Calculate the initial sum of the first k cards
        for i in range(k):
            lSum += cardScore[i]
            
            """ Initialize maxSum with the
             sum of the first k cards"""
            maxSum = lSum

        # Initialize rightIndex to iterate array from last
        rightIndex = len(cardScore) - 1
        
        for i in range(k - 1, -1, -1):
            
            # Remove the score of the ith card from left sum
            lSum -= cardScore[i]
            
            # Add the score of the card
            # from the right to the right sum
            rSum += cardScore[rightIndex]
            
            # Move to the next card from the right
            rightIndex -= 1

            # Update maxSum with the maximum sum found so far
            maxSum = max(maxSum, lSum + rSum)

        # Return the maximum score found
        return maxSum

nums = [1, 2, 3, 4, 5, 6]

# Create an instance of the Solution class
sol = Solution()

result = sol.maxScore(nums, 3)

# Output the maximum score
print("The maximum score is:")
print(result)