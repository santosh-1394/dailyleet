class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """

        intervals.sort(key=lambda x: x[0])

        result = []

        for i in intervals:

            if not result:
                result.append(i)

            elif i[0] <= result[-1][1]:
                result[-1][1] = max(result[-1][1], i[1])

            else:
                result.append(i)

        return result