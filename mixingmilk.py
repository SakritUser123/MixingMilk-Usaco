
with open('mixmilk.in') as f:
    pairs = [list(map(int, line.split())) for line in f]

capacity = [p[0] for p in pairs]

milk = [p[1] for p in pairs]
    


capacity = [10,11,12]
milk = [3,4,5]
for i in range(2):
    
    if (milk[1] + milk[0]) <= capacity[1]:
        milk[1] += milk[0]
        milk[0] = 0
    else:
        diff = milk[0] - capacity[1]
        milk[0] = diff
        milk[1] = capacity[1]
    if i == 1:
        for item in milk:
            print(item)
    if (milk[2] + milk[1]) <= capacity[2]:
        milk[2] += milk[1]
        milk[1] = 0
    else:
        diff = milk[1] - capacity[2]
        milk[1] = diff
        milk[2] = capacity[2]
    
    if (milk[0] + milk[2]) <= capacity[0]:
        milk[0] += milk[2]
        milk[2] = 0
    else:
        diff = milk[2] - capacity[0]
        milk[2] = diff
        milk[0] = capacity[0]

    

    
