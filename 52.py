weather = (1, 0, 1, 0, 0, 0, 1,)

sunny = 0
rainy = 0

for i in weather:
    if i == 0:  
        rainy += 1
    elif i == 1:
        sunny += 1
    else:
        pass


if sunny > rainy:
    print("The weather is good.")
else:
    print("The weather is bad.")