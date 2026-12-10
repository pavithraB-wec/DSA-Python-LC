class Solution(object):
    def chalkReplacer(self, chalk, k):
        total = sum(chalk)
        remaining = k % total

        for i in range(len(chalk)):
            if remaining < chalk[i]:
                return i

            remaining -= chalk[i]