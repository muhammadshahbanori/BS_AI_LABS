import numpy as np

print("---- Task 1 ----")
a1 = np.arange(1,11)
a2 = np.array([[2,4,6],[1,3,5],[7,8,9]])
z = np.zeros((4,4))
o = np.ones((2,5))

print(a1)
print(a2)
print(z)
print(o)


print("\n---- Task 2 ----")
b1 = np.array([[5,10,15],[20,25,30]])
print("shape =", b1.shape)
print("size =", b1.size)
print("type =", b1.dtype)
print("dim =", b1.ndim)


print("\n---- Task 3 ----")
c1 = np.array([10,20,30,40,50,60])
print(c1[0])
print(c1[-1])
print(c1[2])

for i in c1:
    if i > 30:
        print(i, end=" ")
print()


print("\n---- Task 4 ----")
print(c1[1:5])
print(c1[::-1])
print(c1[::2])

m = np.array([[9,8,7],[6,5,4],[3,2,1]])
print(m[0])
print(m[:,1])
print(m[1:])


print("\n---- Task 5 ----")
v1 = np.array([1,2,3,4,5])
res1 = v1 * 5
res2 = v1 + 10
res3 = v1 * v1

print(res1)
print(res2)
print(res3)


print("\n---- Task 6 ----")
b2 = np.array([[2,3,4],[5,6,7]])
print(b2 + 10)
print(b2 * 2)


print("\n---- Task 7 ----")
x = np.array([[2,2],[2,2]])
y = np.array([[1,1],[1,1]])
print(x+y)
print(x-y)


print("\n---- Task 8 ----")
p = np.array([[1,0],[0,1]])
q = np.array([[4,5],[6,7]])
print(np.dot(p,q))
print(p.T)


print("\n---- Task 9 ----")
r = np.random.randint(1,100,(4,4))
print(r)
print("max =", np.max(r))
print("min =", np.min(r))
print("avg =", np.mean(r))

d = np.random.random((2,2))
print(d)


print("\n---- Task 10 ----")
marks = np.array([60,75,82,47,90,33,88,77,69,95])
print(np.mean(marks))
print(np.max(marks))
print(np.min(marks))

count = 0
for i in marks:
    if i > 80:
        count += 1
print("above 80 =", count)

print("fail =", marks[marks < 50])


print("\n---- Task 11 ----")
img = np.random.randint(0,255,(5,5))
print(img)
print(np.max(img))
print(np.min(img))
print(img.shape)


print("\n---- Task 12 ----")
d1 = np.array([5,15,25,35,45])
norm = []
for i in d1:
    val = (i - min(d1)) / (max(d1) - min(d1))
    norm.append(val)

print(norm)


print("\n---- Task 13 ----")
data = np.array([
    [21,20000,0],
    [28,45000,1],
    [35,70000,1],
    [40,90000,0]
])

inputs = data[:,0:2]
output = data[:,2]

print("avg salary =", np.mean(inputs[:,1]))
print("max age =", np.max(inputs[:,0]))
print("shape =", data.shape)