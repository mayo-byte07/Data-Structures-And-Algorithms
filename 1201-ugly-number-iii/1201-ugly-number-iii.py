class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        def gcd(x, y):
            while y:
                x, y = y, x % y
            return x

        def lcm(x, y):
            return (x // gcd(x, y)) * y

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        def count_ugly(x):
            return (
                (x // a) + (x // b) + (x // c)
                - (x // ab) - (x // bc) - (x // ac)
                + (x // abc)
            )

        low = 1
        high = min(2000000000, n * min(a, b, c))

        while low < high:
            mid = low + (high - low) // 2
            if count_ugly(mid) >= n:
                high = mid
            else:
                low = mid + 1

        return low