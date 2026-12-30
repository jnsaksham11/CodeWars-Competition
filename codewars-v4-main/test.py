import numpy as np
def moveProb(p1,p2,p3,p4):
    #pi is the probability of moving in ith direction
    return np.random.choice(np.arange(1, 5), p=[p1, p2, p3, p4])
for i in range(100):
    print(moveProb(0,0.25,0.25,0.5))