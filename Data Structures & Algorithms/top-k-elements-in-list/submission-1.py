class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        count = defaultdict(int)

        for num in nums:
            count[num] += 1 #{1:1,2:2,3:3}

        buckets = [[] for _ in range(len(nums)+1)]#len num is 6+1 = 7  but the index will goes like this from 0 - 6

        for num,freq in count.items():
            buckets[freq].append(num)

        res = []

        for i in range(len(buckets)-1,0,-1):
            for num in buckets[i]:
                res.append(num)    
                if len(res) == k:
                    return res