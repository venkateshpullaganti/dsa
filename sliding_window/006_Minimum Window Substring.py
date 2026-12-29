"""
Given two strings s and t. Find the smallest window substring of s that includes all characters in t (including duplicates) , in the window. Return the empty string "" if no such substring exists.

Example 1:
Input : s = "ADOBECODEBANC" , t = "ABC"

Output : "BANC"

Explanation : The minimum window substring of string s that contains the string t is "BANC".



"""



class BruteSolution:
    """
    Time Complexity:O(N2), where N is the size of the string. The outer loop runs for N time and for each character the inner loop also runs for N times.

    Space Complexity: O(256) . Hash array to store frequency of all the characters.
    """
    def minWindow(self, s: str, t: str) -> str:
        tl = len(t)

        slen = len(s)
        sslen = float("inf")
        sidx = -1 

        for i in range(slen):
            thash = {}
            for c in t:
                if c in thash:
                    thash[c] +=1
                else:
                    thash[c] = 1
            cnt = 0

            for j in range(i, slen):
                if s[j] in thash:
                    if thash[s[j]] > 0:
                        cnt +=1
                    thash[s[j]] -= 1
                else:
                    thash[s[j]] = -1
                 
                if cnt == tl:
                    current_lenth = j-i+1
                    if sslen > current_lenth:
                        sidx = i
                        sslen = current_lenth
        
        return s[sidx:sidx+sslen] if sidx != -1 else ""


class OptimalSolution:
    """
    Time Complexity:O(2N + M ), where N is the size of the string s and M is the size of the string t.
    Space Complexity: O(256) . Hash array to store frequency of all the characters.
    
    """
    def minWindow(self, s: str, t: str) -> str:
        slen = len(s)
        tlen = len(t)

        mapp = {}

        for c in t:
            if c in mapp:
                mapp[c] += 1
            else:
                mapp[c] = 1
        
        l,r = 0,0 
        first_idx = -1
        sslen = float('inf')
        cnt = 0

        while r < slen:
            if s[r] in mapp:
                if mapp[s[r]] > 0:
                    cnt+=1
                mapp[s[r]] -= 1
            else:
                mapp[s[r]] = -1
            
            while cnt == tlen:
                if sslen > r-l+1:
                    first_idx = l
                    sslen = r-l+1

                mapp[s[l]]+=1
                if mapp[s[l]] > 0:
                    cnt-=1
                l+=1

            r+=1
        return s[first_idx:first_idx+sslen] if first_idx != -1 else ""




class Solution:
    """ Function to find the minimum length 
    substring in string s that contains
    all characters from string t. """
    def minWindow(self, s: str, t: str) -> str:
        
        """ Variable to store the minimum 
        length of substring found """
        minLen = float('inf')
        
        """ Variable to store the starting index
        of the minimum length substring """
        sIndex = -1
        
        """ Array to count frequencies
        of characters in string t"""
        hash = [0] * 256
        
        # Count the frequencies of characters in t
        for c in t:
            hash[ord(c)] += 1
            
        count = 0
        l, r = 0, 0
        
        # Iterate through current window 
        while r < len(s):
            # Include the current character in the window
            if hash[ord(s[r])] > 0:
                count += 1
            hash[ord(s[r])] -= 1
                
            """ If all characters from t 
            are found in current window """
            while count == len(t):
                    
                """ Update minLen and sIndex
                if current window is smaller """
                if r - l + 1 < minLen:
                    minLen = r - l + 1
                    sIndex = l
                
                # Remove leftmost character from window
                hash[ord(s[l])] += 1
                if hash[ord(s[l])] > 0:
                    count -= 1
                l += 1
            r += 1
        
        # Return minimum length substring from s
        return s[sIndex:sIndex + minLen] if sIndex != -1 else ""

if __name__ == "__main__":
    s = "ddaaabbca"
    t = "abc"

    # Create an instance of Solution class
    sol = Solution()

    ans = sol.minWindow(s, t)

    # Print the result
    print(f"Minimum length substring containing all characters from \"{t}\" is: {ans}")