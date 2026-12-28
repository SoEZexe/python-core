nums = [1,2,3,1]
seen = set()
found = False
for num in nums:
    if num in seen:
        found = True
    seen.add(num)
print(found)