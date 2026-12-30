class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)

        for i in range(len(temperatures)):
            while stack and stack[-1][0] < temperatures[i]:
                prev_temp, prev_i = stack.pop()
                res[prev_i] = i - prev_i

            stack.append([temperatures[i], i])

        return res