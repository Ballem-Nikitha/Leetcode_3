class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        left=0
        res=0
        ele_set=set()

        for right in range(len(s)):
            if s[right] not in ele_set:
                ele_set.add(s[right])
                res=max(res,right-left+1)
            else:
                while s[right] in ele_set:
                    ele_set.remove(s[left])
                    left+=1
                ele_set.add(s[right])
                res=max(res,right-left+1)
        return res
