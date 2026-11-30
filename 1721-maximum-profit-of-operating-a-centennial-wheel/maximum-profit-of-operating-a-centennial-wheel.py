class Solution(object):
    def minOperationsMaxProfit(self, customers, boardingCost, runningCost):
        waiting = 0
        total_boarded = 0
        max_profit = 0
        rotations = 0
        answer = -1

        i = 0

        while i < len(customers) or waiting > 0:
            if i < len(customers):
                waiting += customers[i]
                i += 1

            boarded = min(waiting, 4)
            waiting -= boarded

            total_boarded += boarded
            rotations += 1

            profit = total_boarded * boardingCost - rotations * runningCost

            if profit > max_profit:
                max_profit = profit
                answer = rotations

        return answer