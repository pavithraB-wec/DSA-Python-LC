class Solution:
    def mergeCharacters(self, s, k):
        chars = list(s)

        while True:
            merged = False
            n = len(chars)

            for i in range(n):
                for j in range(i + 1, min(n, i + k + 1)):
                    if chars[i] == chars[j]:
                        chars.pop(j)
                        merged = True
                        break

                if merged:
                    break

            if not merged:
                break

        return "".join(chars)