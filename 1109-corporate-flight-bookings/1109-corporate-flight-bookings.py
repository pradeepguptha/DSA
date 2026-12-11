class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:

        ans = [0]*n 

        for a , b , c in bookings:
            ans[a-1] += c
            if b < n :
                ans[b] -= c

        for i in range(1, n):
            ans[i] += ans[i-1]

        return ans  
        