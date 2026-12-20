from collections import deque

stack = deque()

# 1. push
stack.append(1)
stack.append(2)
stack.append(3)

# 2. peek, pop
top_item = stack[-1] # 제일 위에 있는 원소
pop = stack.pop() # 3
