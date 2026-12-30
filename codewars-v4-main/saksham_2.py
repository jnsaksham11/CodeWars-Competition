import random
import math

name = "Sakshaham"

def moveStraight(direction, pirate):
    if direction == "n":
        return 1
    if direction == "s":
        return 3
    if direction == "e":
        return 2
    if direction == "w":
        return 4

def getDir(pirate):
    dimy = int(pirate.getDimensionY())
    dimx = int(pirate.getDimensionX())
    position=pirate.getPosition()
    x=int(position[0])
    y=int(position[1])

    if x < dimx - 5 and y < dimy - 5 :
        return 10
    if x > dimx - 5 and y < dimy - 5 :
        return 20
    if x < dimx - 5 and y > dimy - 5 :
        return 30
    if x > dimx - 5 and y > dimy - 5 :
        return 40
    

def getQuad(pirate):
    dimx = int(pirate.getDimensionX())
    dimy = int(pirate.getDimensionY())
    position=pirate.getPosition()
    x=int(position[0])
    y=int(position[1])
   
    if x<dimx/2 and y<dimy/2:
        return 1
    if x>dimx/2 and y<dimy/2:
        return 2
    if x>dimx/2 and y>dimy/2:
        return 3
    if x<dimx/2 and y>dimy/2:
        return 4

def getStarting(pirate):
    dimx = int(pirate.getDimensionX())
    dimy = int(pirate.getDimensionY())
    position=pirate.getPosition()
    x=int(position[0])
    y=int(position[1])
    global X, Y
    if x<dimx/2 and y<dimy/2:
        X=2
        Y=3
    if x>dimx/2 and y<dimy/2:
        X=3
        Y=4
    if x>dimx/2 and y>dimy/2:
        X=4
        Y=5
    if x<dimx/2 and y>dimy/2:
        X=1
        Y=2



def moveTo(x, y, Pirate):
    position = Pirate.getPosition()
    if position[0] == x and position[1] == y:
        return 0
    if position[0] == x:
        return (position[1] < y) * 2 + 1
    if position[1] == y:
        return (position[0] > x) * 2 + 2
    if random.randint(1, 2) == 1:
        return (position[0] > x) * 2 + 2
    else:
        return (position[1] < y) * 2 + 1

v=1
def diag (pirate):
    time = pirate.getCurrentFrame()
    xd=int(pirate.getDeployPoint()[0])
    yd=int(pirate.getDeployPoint()[1])
    
    xz = int(pirate.getDimensionX())
    yz = int(pirate.getDimensionY())
    x=int(pirate.getPosition()[0])
    y=int(pirate.getPosition()[1])
    print(x,y)
    print((xz-xd-1), yz-yd-1)
    if (time %300 < 150):
        return moveTo((xz-xd-1), yz-yd-1, pirate)
    else:
        return moveTo(xd, yd, pirate)

def ActPirate(pirate):
    up = pirate.investigate_up()[0]
    down = pirate.investigate_down()[0]
    left = pirate.investigate_left()[0]
    right = pirate.investigate_right()[0]
    # print("frame",pirate.getCurrentFrame())
    x, y = pirate.getPosition()
    pirate.setSignal("")
    s = pirate.trackPlayers()
    print(getDir(pirate))
    global v
    while v>0:
        getStarting(pirate)
        v-=1
    if up[0:-1] == "island" and down[0:-1] == "island" and right[0:-1] == "island" and left[0:-1] == "island"  :
        # print(pirate.getID())
        px,py = pirate.getPosition()
        return moveTo(px,py,pirate)  

    
    if (
        (up == "island1" and s[0] != "myCaptured")
        or (up == "island2" and s[1] != "myCaptured")
        or (up == "island3" and s[2] != "myCaptured")
    ):
        s = up[-1] + str(x) + "," + str(y - 1)
        pirate.setTeamSignal(s)

    if (
        (down == "island1" and s[0] != "myCaptured")
        or (down == "island2" and s[1] != "myCaptured")
        or (down == "island3" and s[2] != "myCaptured")
    ):
        s = down[-1] + str(x) + "," + str(y + 1)
        pirate.setTeamSignal(s)

    if (
        (left == "island1" and s[0] != "myCaptured")
        or (left == "island2" and s[1] != "myCaptured")
        or (left == "island3" and s[2] != "myCaptured")
    ):
        s = left[-1] + str(x - 1) + "," + str(y)
        pirate.setTeamSignal(s)

    if (
        (right == "island1" and s[0] != "myCaptured")
        or (right == "island2" and s[1] != "myCaptured")
        or (right == "island3" and s[2] != "myCaptured")
    ):
        s = right[-1] + str(x + 1) + "," + str(y)
        pirate.setTeamSignal(s)
        
    # if(pirate.getCurrentFrame()>200):
    #     if getDir(pirate) == 10:
    #         return random.randint(2,3)
    #     if getDir(pirate) == 20:
    #         return random.randint(3,4)
    #     if getDir(pirate) == 30:
    #         return random.randrange(1,5,3)
    #     if getDir(pirate) == 40:
    #         return random.randint(1,2)
                  

    
    # if pirate.getTeamSignal() != "":
    #     s = pirate.getTeamSignal()
    #     l = s.split(",")
    #     x = int(l[0][1:])
    #     y = int(l[1])
    
    #     return moveTo(x, y, pirate)

    else:
        # if(int(pirate.getID())%3==0):
        #     if(pirate.getPosition()[1]==40):
        #         print("l")
        #         return 4
        #     else:
        #         print("r")
        #         return 2
        # else:
        # return random.randint(1, 2)
        # n=random.randint(X,Y)
        # if n>4:
        #     n-=4
        # return n
        return diag(pirate )


def ActTeam(team):
    l = team.trackPlayers()
    s = team.getTeamSignal()

    team.buildWalls(1)
    team.buildWalls(2)
    team.buildWalls(3)
    # print(team.getTeamSignal())
    # print(team.trackPlayers())
    if s:
        island_no = int(s[0])
        signal = l[island_no - 1]
        if signal == "myCaptured":
            team.setTeamSignal("")