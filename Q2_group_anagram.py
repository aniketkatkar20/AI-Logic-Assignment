from collections import defaultdict

def group_anagrams(strs):
    groups = defaultdict(list)

    for s in strs:
        key = ''.join(sorted(s))
        groups[key].append(s)

    return list(groups.values())

n = int(input("Enter number of strings:"))
strs = []

for i in range(n):
    strs.append(input())

result = group_anagrams(strs)
print(result)