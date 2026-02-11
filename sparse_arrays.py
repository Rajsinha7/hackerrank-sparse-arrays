
n = int(input())
strings = []


for i in range(n):
    s = input()
    strings.append(s)

q = int(input())
queries = []

for j in range(q):
    qu = input()
    queries.append(qu)


for query in queries:
    count = 0
    for s in strings:
        if s == query:
            count += 1
    print(count)
)
