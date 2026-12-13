class Solution:
    def averageWaitingTime(self, customers: List[List[int]]) -> float:
        w_times = []
        finished = customers[0][0]
        for arrival, time in customers:
            if arrival == finished:
                w_times.append(time)
                finished = finished+time
            elif arrival < finished:
                w_times.append(time+finished-arrival)
                finished = finished+time
            else:
                w_times.append(time)
                finished = arrival + time
        return sum(w_times)/len(w_times)