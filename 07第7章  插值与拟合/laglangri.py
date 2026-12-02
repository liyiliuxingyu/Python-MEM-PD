def h(x,y,a):
    s=0.0
    for i, (node, t) in enumerate(zip(x, y, strict=True)):
        for j, other in enumerate(x):
            if i != j:
                t *= (a - other) / (node - other)
        s +=t
    return s

x=[1,2]; y=[2,4]
print(h(x,y,1.5))
