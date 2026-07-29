class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low,high=1,max(piles)
        res=high
        while low<=high:
            mid=(low+high)//2
            summ=0
            for i in range(len(piles)):
                summ+=math.ceil(piles[i]/mid)
            if summ<=h:
                res=min(res,mid)
                high=mid-1
            else:
                low=mid+1
        return res
      