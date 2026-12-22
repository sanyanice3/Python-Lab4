from algopack import (PriorityQueue, insertion_sort, merge_sort,
                      power_recursive, quickselect, random_data)

data = random_data(10, seed=1)
print(data)
print(merge_sort(data))
print(insertion_sort(data, key=abs))   # по модулю
print(quickselect(data, 0))            # минимум
print(power_recursive(2, 10))          # 1024

queue = PriorityQueue()
queue.push("потом", priority=2)
queue.push("срочно", priority=1)
print(queue.pop())                     # срочно
print(len(queue))                      # 1