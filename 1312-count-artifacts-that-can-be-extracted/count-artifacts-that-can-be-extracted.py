class Solution(object):
    def digArtifacts(self, n, artifacts, dig):
        excavated = set()

        for r, c in dig:
            excavated.add((r, c))

        count = 0

        for r1, c1, r2, c2 in artifacts:
            complete = True

            for r in range(r1, r2 + 1):
                for c in range(c1, c2 + 1):
                    if (r, c) not in excavated:
                        complete = False
                        break

                if not complete:
                    break

            if complete:
                count += 1

        return count