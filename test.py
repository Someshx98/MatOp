import MatOp as mo

a = [[1, 2, 3, 4],
     [5, 6, 7, 8],
     [9, 10, 11, 12],
     [13, 14, 15, 16]]
b = [[200, 300, 400, 500],
     [300, 400, 500, 600],
     [700, 800, 900, 1000],
     [300, 400, 500, 500]]
c = [[1, 2, 3, 4],
     [7, 8, 9, 10]]

print(mo.shape(c))
mo.display(mo.add(a, b))
mo.display(mo.sub(b, a))
mo.display(mo.mul(a, b))
mo.display(mo.div(b, a))