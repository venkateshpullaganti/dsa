"""
Given a 2D array matrix that is row-wise sorted. The task is to find the median of the given matrix.


Input: matrix=[ [1, 4, 9], [2, 5, 6], [3, 7, 8] ] 

Output: 5

Explanation: If we find the linear sorted array, the array becomes 1 2 3 4 5 6 7 8 9. So, median = 5

"""

class BruteSolution:
    def findMedian(self, matrix):
        arr = []
        for row in matrix:
            for ele in row:
                arr.append(ele)
        
        arr = sorted(arr)
        median_idx = len(arr)//2
        return arr[median_idx]




class OptimalSolution:
    """
    Count the elements using upper bound and when the count > total_ele/2 that is 
    the median.
    
    When the total > total//2 -> save the idx and move to left for ans 
    as there will obviously elements count greater than total/2 on the right side of search space.
    """
    def count_upper_bound(self, matrix, ele):
        cnt = 0

        for arr in matrix:
            low = 0
            high = len(arr)-1
            idx = -1
            while low <= high:
                mid = (low+high)//2

                if arr[mid] <= ele:
                    idx = mid
                    low = mid + 1
                else:
                    high = mid-1
            cnt = cnt + (idx+1)
        return cnt
        

    def findMedian(self, matrix):
        low = float("inf")
        high = float("-inf")
        row_len = len(matrix[0])
        req_count = (len(matrix) * row_len)//2
        
        for arr in matrix:
            if arr[0] < low:
                low=arr[0]
            if arr[row_len-1] > high:
                high = arr[row_len-1]
        
        idx = -1
        while low <= high:
            mid = (low+high)//2

            cnt = self.count_upper_bound(matrix, mid)

            if cnt <= req_count:
                low = mid + 1
            else:
                high = mid-1
                idx = mid
        return idx


class Solution:
    # Function to find the upper bound of an element in a row
    def upperBound(self, arr, x, m):
        low, high = 0, m - 1
        ans = m

        # Apply binary search
        while low <= high:
            mid = (low + high) // 2

            # If arr[mid] > x, it can be a possible upper bound
            if arr[mid] > x:
                ans = mid
                # Look for smaller bound on the left
                high = mid - 1
            else:
                low = mid + 1

        return ans

    # Function to count how many elements in matrix are less than or equal to x
    def countSmallEqual(self, matrix, n, m, x):
        cnt = 0
        for i in range(n):
            cnt += self.upperBound(matrix[i], x, m)
        return cnt

    # Function to find the median in the matrix
    def findMedian(self, matrix):
        n, m = len(matrix), len(matrix[0])
        low, high = float('inf'), float('-inf')

        # Find the minimum and maximum values
        for i in range(n):
            low = min(low, matrix[i][0])
            high = max(high, matrix[i][m - 1])

        req = (n * m) // 2

        # Binary search to find the median
        while low <= high:
            mid = (low + high) // 2

            smallEqual = self.countSmallEqual(matrix, n, m, mid)

            if smallEqual <= req:
                low = mid + 1
            else:
                high = mid - 1

        return low

# Driver code
if __name__ == "__main__":
    matrix = [
        [1, 2, 3, 4, 5],
        [8, 9, 11, 12, 13],
        [21, 23, 25, 27, 29]
    ]

    sol = OptimalSolution()
    result = sol.findMedian(matrix)
    print("The median element is:", result)