class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if len(strs)==1:
            return strs[0]
        elif len(strs) == 0:
            return ""
        else:
            common = strs[0]
            for ele in strs[1:]:
                p=0
                while (p < min(len(ele), len(common))) and (common[p] == ele[p]):
                    p+=1
                    continue
                common = ele[:p]
            return common

                    



        