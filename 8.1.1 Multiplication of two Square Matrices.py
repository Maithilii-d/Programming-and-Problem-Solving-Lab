n = int(input("dimension: "))

print("first matrix:")
A = [list(map(int, input().split())) for _ in range(n)]

print("second matrix:")
B = [list(map(int, input().split())) for _ in range(n)]

result = [[0] * n for _ in range(n)]

for i in range(n):
	for j in range(n):
		for k in range(n):
			result[i][j] += A[i][k] * B[k][j]

print("Resultant Matrix:")
for i in range(n):
	print(*result[i])