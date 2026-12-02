class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        R = {}
        for word in strs:
            sort = ''.join(sorted(word))

            R[sort] = R.get(sort, []) + [word]

        return list(R.values())

    