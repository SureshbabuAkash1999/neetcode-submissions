class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        arr={}
        for i in strs:
            i1 = "".join(sorted(i))
            if i1 not in arr:
                arr[i1]=[]
            arr[i1].append(i)    
        return list(arr.values())