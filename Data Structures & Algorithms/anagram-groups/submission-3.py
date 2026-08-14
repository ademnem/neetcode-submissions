class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # sort each string and group by hashmap
        groups = dict()        
        for text in strs:
            sorted_text = "".join(sorted(text))
            if sorted_text in groups:
                groups[sorted_text].append(text)
            else:
                groups[sorted_text] = [text]
        return list(groups.values())


