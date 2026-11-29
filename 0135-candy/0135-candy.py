class Solution:
    def candy(self, ratings: list[int]) -> int:
        n = len(ratings)
        return_arr = [1] * n
        for i in range(1,n):
            if ratings[i] > ratings[i-1]:
                return_arr[i] = return_arr[i-1] + 1
        for j in range(n-2,-1,-1):
            if ratings[j] > ratings[j+1]:
                return_arr[j] = max(return_arr[j], (return_arr[j+1]+1))
        return sum(return_arr)

