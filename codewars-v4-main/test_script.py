import random
import math
import numpy as np
name = "AataMaaji Satakli"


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
    a=0
    b=0.15
    c=0.75
    d=0.1

    e=0
    f=0.5
    if pirate.getCurrentFrame()%120>60:
        a=0.75
        c=0
        d=0.1
        b=0.15
    
    if ((pirate.getCurrentFrame()%225)>112.5 and pirate.getCurrentFrame()<250) or ((pirate.getCurrentFrame())%190>95 and pirate.getCurrentFrame()>300):
        e=0.5
        f=0
    if ((id%3==0 and id<31) or (id%5==0 and pirate.getCurrentFrame()>400)):
        if(Xdep==0 and Ydep==0):
            return moveProb(a,b,c,d) 
        elif(Xdep==0 and Ydep==39):
            return moveProb(b,c,d,a)      
        elif(Xdep==39 and Ydep==39):
            return moveProb(c,d,a,b)  
        elif(Xdep==39 and Ydep==0):
            return moveProb(a,d,c,b)    
    if ((id%3==1 and id<31) or (id%5==1 and pirate.getCurrentFrame()>400)):
        if(Xdep==0 and Ydep==0):
            return moveProb(d,c,b,a)    
        elif(Xdep==0 and Ydep==39):
            return moveProb(c,b,a,d)     
        elif(Xdep==39 and Ydep==39):
            return moveProb(b,a,d,c)  
        elif(Xdep==39 and Ydep==0):
            return moveProb(d,a,b,c)   
    elif id%3==2 or id>31:
        print(e,f)
        if(Xdep==0 and Ydep==0):
            return moveProb(e,f,f,e)    
        elif(Xdep==0 and Ydep==39):
            return moveProb(f,f,e,e)     
        elif(Xdep==39 and Ydep==39):
            return moveProb(f,e,e,f)  
        elif(Xdep==39 and Ydep==0):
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
    # print(pirate.getDeployPoint())
    Xdep, Ydep=pirate.getDeployPoint()
    move_x_diag,move_y_diag=getStarting(Xdep,Ydep,pirate)

    if up[0:-1] == "island" and down[0:-1] == "island" and right[0:-1] == "island" and left[0:-1] == "island" and int(pirate.getID()) < 8:
        #centre pe chhodne ke liye
        px,py=pirate.getPosition()
        return moveTo(px,py,pirate)

    if pirate.getCurrentFrame()>1000:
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

        
        if (pirate.getTeamSignal() != "" and pirate.getCurrentFrame()>200):
            s = pirate.getTeamSignal()
            l = s.split(",")
            x = int(l[0][1:])
            y = int(l[1])
        
            return moveTo(x, y, pirate)

    
    l = pirate.trackPlayers()
        # print(l)
    if 0<pirate.getCurrentFrame()<1400: #split yourself
        return moveToQuad(Xdep,Ydep,pirate)
    else:
        return random.randint(1,4)

def ActTeam(team):
    l = team.trackPlayers()
    s = team.getTeamSignal()
    print(team.getTotalPirates())

    if team.getCurrentFrame()>1000:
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
