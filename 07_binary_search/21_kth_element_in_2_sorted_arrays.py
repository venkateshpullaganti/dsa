"""
Given two sorted arrays a and b of size m and n respectively. Find the kth element of the final sorted array.

Example 1:
Input: a = [2, 3, 6, 7, 9], b = [1, 4, 8, 10], k = 5

Output: 6
Explanation: The final sorted array would be [1, 2, 3, 4, 6, 7, 8, 9, 10]. The 5th element of this array is 6.

"""

class Solution:
    """
    Complexity Analysis: 
    Time Complexity:O(log(min(M, N))), where M and N are the sizes of two given arrays. As, binary search is being applied on the range [max(0, k-N2), min(k, N1)]. The range length <= min(M, N).

    Space Complexity: As no additional space is used, so the Space Complexity is O(1).
    """
    def kthElement(self, a, b, k):
        n1 = len(a)
        n2 = len(b)

        if n1 > n2:
            return self.kthElement(b,a,k)

        low = max(0, k-n2)
        high = min(k, n1)
        left = k

        while low <= high:
            mid1 = (low+high)//2
            mid2 = left - mid1

            l1 = a[mid1-1] if mid1-1 >= 0 else float('-inf')
            l2 = b[mid2-1] if mid2 -1 >= 0 else float('-inf')

            r1 = a[mid1] if mid1 < n1 else float('inf')
            r2 = b[mid2] if mid2 < n2 else float('inf')

            if l1 <= r2 and l2 <= r1:
                return max(l1,l2)
            elif l1 > r2:
                high = mid1-1
            else:
                low = mid1+1
        return 0