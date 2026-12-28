"""
Given a string, S. Find the length of the longest substring without repeating characters.

Example 1:
Input : S = "abcddabac"

Output : 4

Explanation : The answer is "abcd" , with a length of 4.

Example 2:
Input : S = "aaabbbccc"

Output : 2

Explanation : The answers are "ab" , "bc". Both have maximum length 2.

"""


class BruteSolution:
    def longestNonRepeatingSubstring(self, s):
        """ Find all the substrings and save the length. 
        
        Time: O(n^2)
        Space: O(256)
        """
        n = len(s)
        i = 0
        longest_sub = 0
        for i in range(n):
            has = [0] * 256
            sub_str = ""
            for j in range(i,n):
                if has[ord(s[j])] == 1:
                    break
                else:
                    has[ord(s[j])] = 1

                sub_str = sub_str + s[j]

                if len(sub_str) > longest_sub:
                    longest_sub = len(sub_str)
        return longest_sub





class OptimalSolution:
    def longestNonRepeatingSubstring(self, s):
        """
        We take two pointers that will be our substring and move the 
        right adding more characters, if found a repeating char move
        left after that char. track their indexes and save the max_len

        Time: O(N), only moving right from 0 -> n
        Space: O(256) for hashing
        """
        n=len(s)
        max_len = 0

        mpp = [-1] * 256
        l = r = 0
        while(r < n):
            if mpp[ord(s[r])] != -1:
                if mpp[ord(s[r])] >= l:
                    l = mpp[ord(s[r])] + 1
            length = r-l+1
            max_len = max(length, max_len)
            mpp[ord(s[r])] = r
            r += 1
        return max_len
        