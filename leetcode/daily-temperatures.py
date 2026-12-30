class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack = []
        final = [0] * len(temperatures)

        for idx in range(len(temperatures)):
            temp = temperatures[idx]

            while (len(stack) > 0 and temperatures[stack[-1]] < temp):
                prev_idx = stack.pop()
                final[prev_idx] = idx - prev_idx

            stack.append(idx)

        return final