from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for s in strs:
            # 这是整个算法的核心魔术
            # 1、sorted(s)：把字符串s拆成单个字符的列表，并按字母顺序（ASCII / Unicode）排序。
            # 例如：s = "eat" → sorted("eat")  返回['a', 'e', 't']。
            # 2、''.join(...)：用空字符串把排序后的字符列表拼接回去，变成一个新的标准字符串。
            # 例如：''.join(['a', 'e', 't']) 得到 "aet"。
            sorted_s = ''.join(sorted(s))
            if sorted_s not in d:
                d[sorted_s] = []
            d[sorted_s].append(s)
        return list(d.values())

strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(Solution().groupAnagrams(strs))