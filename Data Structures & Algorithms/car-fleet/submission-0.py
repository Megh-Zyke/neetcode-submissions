class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        travel = [target - x for x in position]
        time_ = [t / s for t, s in zip(travel, speed)]

        zipped = sorted(zip(position , time_), key=lambda x: x[0], reverse =True)
        
        fleets = 1
        curr_time = zipped[0][1]

        for i in range(1, len(zipped)):
            _, t = zipped[i]
            if t > curr_time:
                fleets += 1
                curr_time = t

        return fleets