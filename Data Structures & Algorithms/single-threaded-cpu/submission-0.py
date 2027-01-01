import heapq
from typing import List


class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        indexed_tasks = sorted((enqueue, proc, i) for i, (enqueue, proc) in enumerate(tasks))
        heap = []
        res = []
        time = 0
        idx = 0
        n = len(indexed_tasks)

        while idx < n or heap:
            if not heap and time < indexed_tasks[idx][0]:
                time = indexed_tasks[idx][0]

            while idx < n and indexed_tasks[idx][0] <= time:
                enqueue, proc, i = indexed_tasks[idx]
                heapq.heappush(heap, (proc, i))
                idx += 1

            proc, i = heapq.heappop(heap)
            time += proc
            res.append(i)

        return res
