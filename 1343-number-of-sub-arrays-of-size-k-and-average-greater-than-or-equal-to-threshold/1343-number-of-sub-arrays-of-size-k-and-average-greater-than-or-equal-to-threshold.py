class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        

        curr_sum = sum(arr[:k])
        l = 0 
        count = 0 
        if curr_sum >= threshold * k:
            count += 1

        for r in range(k ,len(arr)):
            
            curr_sum += arr[r] - arr[l]
            if curr_sum >= threshold*k :
                count +=1 
            l+=1

        return count 