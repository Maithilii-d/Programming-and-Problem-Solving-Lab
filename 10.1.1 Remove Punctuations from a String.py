s = input()

result = ""
for char in s:
	if char.isalnum() or char.isspace(): 
		result += char

print(result)