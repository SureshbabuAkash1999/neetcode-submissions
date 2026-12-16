import heapq
from collections import deque
class Solution:
    def leastInterval(self, tasks, n):
        task_count = {}
        heap = []
        cooldown = deque()
        counter = 0
        for task in tasks:
            if task not in task_count:
                task_count[task] = 1
            else:
                task_count[task]+=1
        for count in task_count.values():
            heap.append(count)
        heapq.heapify_max(heap)
        while heap or cooldown:
            counter+=1
            if heap:
                current_task = heapq.heappop_max(heap)
                current_task-=1
                if current_task>0:
                    cooldown.append([current_task, counter+n])
            if cooldown:
                if cooldown[0][1] == counter:
                    current_task = cooldown.popleft()
                    heapq.heappush_max(heap, current_task[0])
        return counter