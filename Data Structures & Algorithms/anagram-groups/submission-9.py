class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        res = defaultdict(list)

        for words in strs:
            
            sorted_word = sorted(words)

            key = "".join(sorted_word)

            res[key].append(words)

        return list(res.values())
            