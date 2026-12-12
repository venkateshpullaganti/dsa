"""
Given two sorted arrays arr1 and arr2 of size m and n respectively, return the median of the two sorted arrays.

The median is defined as the middle value of a sorted list of numbers. In case the length of the list is even, the median is the average of the two middle elements.


Example 1:
Input: arr1 = [2, 4, 6], arr2 = [1, 3, 5]

Output: 3.5

Explanation: The array after merging arr1 and arr2 will be [ 1, 2, 3, 4, 5, 6 ]. As the length of the merged list is even, the median is the average of the two middle elements. Here two medians are 3 and 4. So the median will be the average of 3 and 4, which is 3.5.

"""

class BruteSolution:
    """
    Complexity Analysis: 
    Time Complexity:O(N1+N2), where N1 and N2 are the sizes of the given arrays. As, both are arrays are being traversed linearly.

    Space Complexity:O(N1+N2), As, an extra array of size (N1+N2) is being used to solve this problem.

    
    """
    def median(self, arr1, arr2):
        arr3 = []
        l1 = len(arr1)
        l2 = len(arr2)

        i = 0
        j = 0

        while i < l1 and j < l2:
            if arr1[i] < arr2[j]:
                arr3.append(arr1[i])
                i+=1
            else:
                arr3.append(arr2[j])
                j += 1
        
        while i <l1:
            arr3.append(arr1[i])
            i+=1
        
        while j < l2:
            arr3.append(arr2[j])
            j+=1

        tl = len(arr3)
        if tl%2 == 0:
            return (arr3[(tl//2)-1] + arr3[(tl//2)])/2
        else:
            return (arr3[tl//2])




class BetterSolution:
    """
    Complexity Analysis: 
    Time Complexity:O(N1+N2), where N1 and N2 are the sizes of the given arrays. As, both are arrays are being traversed linearly.

    Space Complexity: As no additional space is used, so the Space Complexity is O(1).
    
    """
    def median(self, arr1, arr2):
        l1 = len(arr1)
        l2 = len(arr2)
        n = l1+l2

        ind2 = n//2
        ind1 = ind2-1

        i = 0
        j = 0
        cnt = 0
        ind1ele, ind2ele = -1,-1

        while i < l1 and j < l2:
            if arr1[i] < arr2[j]:
                if cnt == ind1:
                    ind1ele = arr1[i]
                if cnt == ind2:
                    ind2ele = arr1[i]
                i += 1
                cnt +=1 
            else:
                if cnt == ind1:
                    ind1ele = arr2[j]
                if cnt == ind2:
                    ind2ele = arr2[j]
                j += 1
                cnt +=1 
            
            

        while i < l1:
            if cnt == ind1:
                ind1ele = arr1[i]
            if cnt == ind2:
                ind2ele = arr1[i]
            i+=1
            cnt+=1
        
        while j < l2:
            if cnt == ind1:
                ind1ele = arr2[j]
            if cnt == ind2:
                ind2ele = arr2[j]
            j+=1
            cnt+=1

        if n%2 == 1:
            return float(ind2ele) 
        else:
            return float((ind1ele + ind2ele)/2)


        
class OptimalSolution:
    """
    Complexity Analysis: 
    Time Complexity: O(log(min(N1,N2))), where N1 and N2 are the sizes of two given arrays. As, binary search is being applied on the range [0, min(N1, N2)]

    Space Complexity: As no additional space is used, so the Space Complexity is O(1).
    
    """
    def median(self, arr1, arr2):
        n1 = len(arr1)
        n2 = len(arr2)

        if n1 > n2: 
            return self.median(arr2, arr1)
        
        n = n1+n2
        left = (n1+n2+1)//2

        low, high = 0, n1

        while low <= high:
            mid1 = (low+high)//2
            mid2 = left - mid1

            l1,l2 = float('-inf'),float('-inf')
            r1,r2 = float('inf'),float('inf')

            if (mid1 - 1 >= 0):
                l1 = arr1[mid1 - 1]
            if (mid2 - 1 >= 0):
                l2 = arr2[mid2 - 1]
            if mid1 < n1:
                r1 = arr1[mid1]
            if mid2 < n2:
                r2 = arr2[mid2]
            
            if l1 <= r2 and l2 <= r1:
                if n % 2 == 1:
                    return max(l1,l2)
                else:
                    return (max(l1,l2) + min(r1,r2))/2.0
            elif l1 > r2:
                high = mid1 - 1
            else:
                low = mid1 + 1
        return 0
        




class Solution:
    #Function to find the median of two sorted arrays.
    def median(self, arr1, arr2):
        # Size of two given arrays
        n1, n2 = len(arr1), len(arr2)

        """ Ensure arr1 is not larger than 
        arr2 to simplify implementation"""
        if n1 > n2:
            return self.median(arr2, arr1)

        n = n1 + n2
        # Length of left half
        left = (n1 + n2 + 1) // 2 

        # Apply binary search
        low, high = 0, n1
        while low <= high:
            # Calculate mid index for arr1
            mid1 = (low + high) // 2 
            
            # Calculate mid index for arr2
            mid2 = left - mid1 

            # Calculate l1, l2, r1, and r2
            l1 = arr1[mid1 - 1] if mid1 > 0 else float('-inf')
            r1 = arr1[mid1] if mid1 < n1 else float('inf')
            l2 = arr2[mid2 - 1] if mid2 > 0 else float('-inf')
            r2 = arr2[mid2] if mid2 < n2 else float('inf')

            if l1 <= r2 and l2 <= r1:
                # If condition for finding median is satisfied
                if n % 2 == 1:
                    return max(l1, l2)
                else:
                    return (max(l1, l2) + min(r1, r2)) / 2.0
            elif l1 > r2:
                # Eliminate the right half of arr1
                high = mid1 - 1
            else:
                # Eliminate the left half of arr1
                low = mid1 + 1
        # Dummy statement
        return 0

if __name__ == "__main__":
    arr1 = [1, 4, 7, 10, 12]
    arr2 = [2, 3, 6, 15]

    # Create an instance of the Solution class
    sol = Solution()

    # Print the median of the two sorted arrays
    print(f"The median of two sorted arrays is {sol.median(arr1, arr2)}")