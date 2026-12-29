class Solution:
    def findMinArrowShots(self, points) -> int:
        points.sort(key=lambda b: b[1])
        arrows_used = 0
        last = -1
        for top, bottom in points:
            if top > last:
                arrows_used += 1
                last = bottom
        return arrows_used

#runtime: 67ms, beats 70.65%
#memory: 53.48MB, beats 34.24%