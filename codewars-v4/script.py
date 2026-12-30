import random
import math
import numpy as np
name = "Segfaulters"


def getStarting(Xdep,Ydep,pirate):
#returns the 2 directions which enable it to move towards the diagonally opposite enemy base 
    dimX= pirate.getDimensionX()
    dimY= pirate.getDimensionY()

    cenX=dimX//2
    cenY=dimY//2

    if Xdep<cenX and Ydep<cenY:
        move_x_diag=2
        move_y_diag=3
    elif Xdep>cenX and Ydep<cenY:
        move_x_diag=3
        move_y_diag=4
    elif Xdep>cenX and Ydep>cenY:
        move_x_diag=4
        move_y_diag=5
    elif Xdep<cenX and Ydep>cenY:
        move_x_diag=1
        move_y_diag=2
    return (move_x_diag,move_y_diag)
 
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
def moveProb(p1,p2,p3,p4):
    #pi is the probability of moving in ith direction
    return np.random.choice(np.arange(1, 5), p=[p1, p2, p3, p4])
     

def moveToQuad(Xdep,Ydep,pirate):
    id=int(pirate.getID())
    dimX=pirate.getDimensionX()
    dimY=pirate.getDimensionY()

    a=0 #0
    b=0.2 #0.15
    c=0.8 #0.75
    d=0 #0.1

    e=0
    f=0.5
    # gx=dimX*2*math.sqrt(2)
    # gy=dimY*2*math.sqrt(2)

    if ((pirate.getCurrentFrame()%(((8*dimX)//3)))>((4*dimX)//3)): # ...%120>60
        a=0.8  #0.75
        c=0 #0
        d=0.2 #0.1
        b=0  #0.15
    
    if (((pirate.getCurrentFrame()%(int(5.2*dimX)))>(2.6*dimX) and pirate.getCurrentFrame()<(4*dimX)) or ((pirate.getCurrentFrame())%int(4*dimX)>(2*dimX) and pirate.getCurrentFrame()>(4*dimX))):
        #till 250 frames timeperiod of oscillation is 225 after that time per is 190
        e=0.5
        f=0
    if ((id%3==0 and id<25) or (id%5==0 and pirate.getCurrentFrame()>(10*dimX))):
        if(Xdep==0 and Ydep==0):
            return moveProb(a,b,c,d) 
        elif(Xdep==0 and Ydep==dimY-1):
            return moveProb(b,c,d,a)      
        elif(Xdep==dimX-1 and Ydep==dimY-1):
            return moveProb(c,d,a,b)  
        elif(Xdep==dimX-1 and Ydep==0):
            return moveProb(a,d,c,b)    
    if ((id%3==1 and id<25) or (id%5==1 and pirate.getCurrentFrame()>(10*dimX))):
        if(Xdep==0 and Ydep==0):
            return moveProb(d,c,b,a)    
        elif(Xdep==0 and Ydep==dimY-1):
            return moveProb(c,b,a,d)     
        elif(Xdep==dimX-1 and Ydep==dimY-1):
            return moveProb(b,a,d,c)  
        elif(Xdep==dimX-1 and Ydep==0):
            return moveProb(d,a,b,c)   
    elif id%3==2 or id>25:
        if(Xdep==0 and Ydep==0):
            return moveProb(e,f,f,e)    
        elif(Xdep==0 and Ydep==dimY-1):
            return moveProb(f,f,e,e)     
        elif(Xdep==dimX-1 and Ydep==dimY-1):
            return moveProb(f,e,e,f)  
        elif(Xdep==dimX-1 and Ydep==0):
            return moveProb(e,e,f,f)

def ActPirate(pirate):
    up = pirate.investigate_up()[0]
    down = pirate.investigate_down()[0]
    left = pirate.investigate_left()[0]
    right = pirate.investigate_right()[0]
    x, y = pirate.getPosition()
    pirate.setSignal("")
    s = pirate.trackPlayers()
    print(pirate.getCurrentFrame())
    dimX= pirate.getDimensionX()
    Xdep, Ydep=pirate.getDeployPoint()
    move_x_diag,move_y_diag=getStarting(Xdep,Ydep,pirate)

    if up[0:-1] == "island" and down[0:-1] == "island" and right[0:-1] == "island" and left[0:-1] == "island" and (int(pirate.getID()) < 8 or 20<int(pirate.getID())<25 or 33<int(pirate.getID())<37) :
        #centre pe chhodne ke liye
        px,py=pirate.getPosition()
        return moveTo(px,py,pirate)

    if pirate.getCurrentFrame()>(20*dimX):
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

        
        if (pirate.getTeamSignal() != "" and pirate.getCurrentFrame()>(5*dimX)):
            s = pirate.getTeamSignal()
            l = s.split(",")
            x = int(l[0][1:])
            y = int(l[1])
        
            return moveTo(x, y, pirate)

    
    l = pirate.trackPlayers()
        # print(l)
    if 0<pirate.getCurrentFrame()<(40*dimX): #split yourself
        return moveToQuad(Xdep,Ydep,pirate)
    else:
        return random.randint(1,4)

def ActTeam(team):
    l = team.trackPlayers()
    s = team.getTeamSignal()
    dimX= team.getDimensionX()
    dimY= team.getDimensionY()
    print(team.getTotalPirates())

    if team.getCurrentFrame()>(20*dimX):
        team.buildWalls(1)
        team.buildWalls(2)
        team.buildWalls(3)
        print(team.getTeamSignal())
        print(team.trackPlayers())
        if s:
            island_no = int(s[0])
            signal = l[island_no - 1]
            if signal == "myCaptured":
                team.setTeamSignal("")
