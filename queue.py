from collections import deque
thing = deque((33,3,3,3,3,3,5,5,35,3))
print(thing)
thing.append(328)

thing.popleft()
print(thing)