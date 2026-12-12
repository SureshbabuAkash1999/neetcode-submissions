import heapq
from collections import deque
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        task_count = {}
        heap=[]
        time = 0
        d = deque()
        for task in tasks:
            if task not in task_count:
                task_count[task] = 1
            else:
                task_count[task]+=1        
        for count in task_count.values():
            heap.append(count)
        heapq.heapify_max(heap)
        while heap or d:
            time+=1
            if heap:
                task = heapq.heappop_max(heap)
                task-=1
                if task>0:
                    d.append([task, time+n])
            if d:
                if d[0][1] == time:
                    append_task = d.popleft()
                    heapq.heappush_max(heap, append_task[0])
        return time