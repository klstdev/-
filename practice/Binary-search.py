A = list(map(int, input().split()))
target = int(input())

A.sort()

left = 0
right = len(A) - 1

while left <= right:
  mid = (left + right) // 2

  if A[mid] == target:
    print(mid)
    break
  elif A{mid] < target:
    left = mid + 1
  else:
    right = mid - 1
else:
  print(-1)
