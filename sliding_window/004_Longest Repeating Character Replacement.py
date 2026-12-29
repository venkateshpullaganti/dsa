
"""
Given an integer k and a string s, any character in the string can be selected and changed to any other uppercase English character. This operation can be performed up to k times. After completing these steps, return the length of the longest substring that contains the same letter.

Example 1:
Input : s = "BAABAABBBAAA" , k = 2

Output : 6

Explanation : we can change the B present at index 0 , 3 (0 base indexing) to A.

The new string is "AAAAAABBBAAA".

The substring "AAAAAA" is the longest substring having same letter with length 6.

"""
class BruteSolution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        Basically generate all the substrings, find the max frequency of an char in that substring.
        The chars that needs to be replaced is total len - max_freq char = count of replacement.
        If replacement is < k, save to maxlen else break and go for next.

        Time Complexity:O(N^2), where N is the size of the array. Iterating the array twice using two for loops.

        Space Complexity: O(26) . Hash array to store the frequencies of the capital letters.
    
        """
        n = len(s)
        mlen = 0
        for i in range(n):
            hmap = [0] * 26
            maxfreq = 0
            for j in range(i, n):
                hmap[ord(s[j])-ord("A")]+=1
                maxfreq = max(maxfreq,hmap[ord(s[j])-ord("A")])

                changes = (j-i+1) - maxfreq

                if changes <= k:
                    mlen = max(mlen, j-i+1)
                else:
                    break
        return mlen

                

class BetterSolution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        We use sliding window and the shrinking the window to always manage it to be correct substring window
        when the changes > k, we reduce shrink the window moving the left till it is valid.
        At each iter save the max len and move on.

        Time Complexity: O(2N), where N is the size of the string. The outer and the inner loop is running for N times each. 
            The outer loop runs N time, but the inner loop runs at most in worst case N times. 
        
        Space Complexity: O(26) as no extra space is being used.
        """
        n = len(s)
        mlen = 0

        l = r = 0
        freq = [0] * 26
        maxfreq = 0
        while r < n:
            idx = ord(s[r])-ord("A")
            freq[idx] += 1

            maxfreq = max(maxfreq,freq[idx])

            changes = (r-l+1) - maxfreq

            if changes > k:
                while changes > k:
                    freq[ord(s[l]) - ord("A")] -= 1
                    l += 1
                    maxfreq = max(maxfreq,freq[idx])
                    changes = (r-l+1) - maxfreq
            
            mlen = max(mlen, r-l+1)
            r+=1
        return mlen


class OptimalSolution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        In the sliding window approach, instead of shrinking the whole window we just move the left pointer 
        1 step to right and update the max_freq and freq hash. 
        
        
        """
        n = len(s)
        mlen = 0

        l = r = 0
        freq = [0] * 26
        maxfreq = 0
        while r < n:
            idx = ord(s[r])-ord("A")
            freq[idx] += 1

            maxfreq = max(maxfreq,freq[idx])

            changes = (r-l+1) - maxfreq

            if changes > k:
                freq[ord(s[l]) - ord("A")] -= 1
                l += 1

            mlen = max(mlen, r-l+1)
            r+=1
        return mlen



class Solution:
    """
    Function to find the longest substring 
    with at most k characters replaced
    """
    def characterReplacement(self, s: str, k: int) -> int:
        
        """ Variable to store the maximum
        length of substring found"""
        maxLen = 0
        
        """ Variable to track the maximum frequency
        of any single character in the current window"""
        maxFreq = 0
        
        # Pointers to maintain the current window [l, r]
        l = 0
        r = 0
        
        # Hash array to count frequencies of characters
        hash = [0] * 26

        # Iterate through each starting point of substring
        while r < len(s):
            
            """ Update frequency of current
            character in the hash array"""
            hash[ord(s[r]) - 65] += 1
            
            # Update max frequency encountered
            maxFreq = max(maxFreq, hash[ord(s[r]) - 65])
            
            # Check if current window is invalid
            if (r - l + 1) - maxFreq > k:
                
                """ Slide the left pointer to
                make the window valid again"""
                hash[ord(s[l]) - ord('A')] -= 1
                
                # Move left pointer forward
                l += 1
            
            """ Update maxLen with the length
            of the current valid substring"""
            maxLen = max(maxLen, r - l + 1)
            
            # Move right pointer forward to expand window
            r += 1

        """ Return the maximum length of substring
        with at most k characters replaced"""
        return maxLen

if __name__ == "__main__":
    s = "AABABBA"
    k = 2

    # Create an instance of Solution class
    sol = Solution()

    length = sol.characterReplacement(s, k)

    # Print the result
    print(f"Maximum length of substring with at most {k} characters replaced: {length}")