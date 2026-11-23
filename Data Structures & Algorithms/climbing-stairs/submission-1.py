class Solution:
    arr = dict()
    def climbStairs(self, n: int) -> int:
        if n == 0:
            return 1
        elif n < 0:
            return 0
        else:
            if self.arr.get(n-1):
                one = self.arr[n-1]
            else:
                one = self.climbStairs(n-1)
                self.arr[n-1] = one

            if self.arr.get(n-2):
                two = self.arr[n-2]
            else:
                two = self.climbStairs(n-2)
                self.arr[n-2] = two

            return one + two