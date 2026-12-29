"""
Given a string s and an integer k.Find the length of the longest substring with at most k distinct characters.

Example 1:
Input : s = "aababbcaacc" , k = 2

Output : 6

Explanation : The longest substring with at most two distinct characters is "aababb".

The length of the string 6.
"""



class BruteSolution:
    """
    Time Complexity:O(N^2), where N is the size of the array. As for every element of the array the inner loop runs for N times.

    Space Complexity: O(k), as at most the map data structure is holding k elements.
    """
    def kDistinctChar(self, s, k):
        n = len(s)

        max_len = 0

        for i in range(n):
            freq = [0] * 256
            for j in range(i, n):
                idx = ord(s[j])

                freq[idx] = 1
                
                distinct_chars = 0
                for ch in range(256):
                    distinct_chars+=freq[ch]

                if distinct_chars <= k:
                    max_len = max(max_len, j-i+1)
                else:
                    break
        return max_len


class BetterSolution:
    """
    Time Complexity:O(2N), where N is the size of the array. As the other while loop runs for N time and the inner while loop runs for N time in total throghto the program. Ignore the contribution of map data structure in the time complexity as size of the map is extremely small.

    Space Complexity: O(k) , as at most the map data structure is holding k elements.

    """
    def kDistinctChar(self, s, k):
        n = len(s)

        mlen = 0
        l = r = 0

        char_map = dict()

        while r < n:
            if char_map.get(s[r]):
                char_map[s[r]]+=1
            else:
                char_map[s[r]] = 1
            # char_map[s[r]] = char_map[s[r]]+1 if char_map[s[r]] else 1

            if len(char_map) <= k:
                mlen = max(mlen, r-l+1)
            else:
                while len(char_map) > k:
                    char_map[s[l]] = char_map[s[l]] - 1
                    if char_map[s[l]] == 0:
                        del char_map[s[l]]
                    l +=1
            r+=1
        return mlen



class OptimalSolution:
    """
    Time Complexity:O(N), where N is the size of the array. As the other while loop runs for N times only. Ignore the contribution of map data structure in the time complexity as size of the map is extremely small.

    Space Complexity: O(k) , as at most the map data structure is holding k elements.
    
    """
    def kDistinctChar(self, s, k):
        n = len(s)

        mlen = 0
        l = r = 0

        char_map = dict()

        while r < n:
            if char_map.get(s[r]):
                char_map[s[r]]+=1
            else:
                char_map[s[r]] = 1
            # char_map[s[r]] = char_map[s[r]]+1 if char_map[s[r]] else 1

            if len(char_map) <= k:
                mlen = max(mlen, r-l+1)
            else:
                char_map[s[l]] = char_map[s[l]] - 1
                if char_map[s[l]] == 0:
                    del char_map[s[l]]
                l +=1
            r+=1
        return mlen


class Solution:
    """ Function to find the maximum length of 
    substring with at most k distinct characters """
    def kDistinctChar(self, s, k):
        
        # Length of the input string
        n = len(s)
        
        # Variable to store the 
        # maximum length of substring
        maxLen = 0
        
        # Map to track the count of each
        # character in the current window
        mpp = {}
        
        # Pointers for the sliding window approach
        l, r = 0, 0
        
        while r < n:
            charR = s[r]
            mpp[charR] = mpp.get(charR, 0) + 1
            
            # If number of different characters exceeds
            # k, shrink the window from the left
            if len(mpp) > k:
                charL = s[l]
                mpp[charL] -= 1
                if mpp[charL] == 0:
                    del mpp[charL]
                l += 1
            
            # If number of different characters 
            # is at most k, update maxLen
            if len(mpp) <= k:
                maxLen = max(maxLen, r - l + 1)
            
            r += 1
        
        # Return the maximum length
        return maxLen

if __name__ == "__main__":
    s = "aaabbccd"  
    k = 2
    
    # Create an instance of Solution class
    sol = Solution()
    
    length = sol.kDistinctChar(s, k)
    
    # Print the result
    print(f"Maximum length of substring with at most {k} distinct characters: {length}")