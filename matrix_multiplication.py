
# Multiplying a 1-D sequence of corresponding element in another sequence of the same length elementwise.

a=[1,2,3,4,5,6,7,8,9,10]
b=[2,3,4,5,6,7,8,9,10,11]
c=[]

for i in range(len(a)):
  c.append(a[i]*b[i])

print(c)

# This demonstrates element wise multiplication. But if the elements in each list were in millions then the computation time due to looping will be huge;
# therefore in that case we use numpy.


# Multiply a 2D martix with a 2D matrix element wise.

a=[[1,2,3,4,5],[6,7,8,9,10]]
b=[[1,2,3,4,5],[6,7,8,9,10]]

print (len(a))
print (len (a[0]))

row=len(a)
column=len(a[0])

c=[]

# Iterate through rows
for i in range(len(a)):

    row = []

    # Iterate through columns
    for j in range(len(a[i])):

        result = a[i][j] * b[i][j]

        row.append(result)

    c.append(row)

print(c)

# Here we notice the for a 3D matrix we will have to use 3 nested loops, which further increase the computational complexity.
# Therefore we use numpy.
