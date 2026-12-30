import random
import math
import numpy as np
name = "scriptblue"


def getStarting(Xdep,Ydep,pirate):
#returns the 2 directions which enable it to move towards the diagonally opposite enemy base 
    dimX= pirate.getDimensionX()
    dimY= pirate.getDimensionY()

    cenX=dimX//2
    cenY=dimY//2
    

    # x, y =pirate.getPosition()
    # global X, Y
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
    # print("abcd")
        
# def split(pirate):
#     # if pirate.getID() != "":
#     pid=int(pirate.getID())
#     b= pid%2==0
#     # print("Split is called with ", b) 
#     if X==1:
#         if b: return 4
#         else: return 2
#     if X==2:
#         if b: return 3
#         else: return 1
#     if X==3:
#         if b: return 4
#         else: return 2
#     if X==4:
#         if b: return 3
#         else: return 1
 
# going =True

# def navigateBoundary(x, y, pirate):
#     # f=0
#     global going
#     if 0<x<40 and 0<y<40 and going:
#         # if f>0:
#         n=random.randint(X,Y)
#         if n>4 : 
#             n-=4
#         return n
#     if 0<x<40 and 0<y<40 and  (not going):
#         return split(pirate)
    
#     #corner cases
#     if x==40 and y==40:
#         # f+=1
#         if X==2:
#             going=False
#         n=random.randint(4,5)
#         if n>4 : 
#             n-=4
#         return n
#     if x==0 and y==0:
#         # f+=1
#         if X==4:
#             going=False
#         n=random.randint(2,3)
#         return n
#     if x==0 and y==40:
#         # f+=1
#         if X==3:
#             going=False
#         n=random.randint(1,2)
#         return n
#     if x==40 and y==0:
#         # f+=1
#         if X==1:
#             going=False
#         n=random.randint(3,4)
#         return n
    
#     #boundary
#     if x==0:
#         # f+=1
#         if X==3 or X==4:
#             going=False
#         n=random.randint(1,3)
#         return n
#     if x==40:
#         # f+=1
#         if X==1 or X==2:
#             going=False
#         n=random.randint(3,5)
#         if n>4 : 
#             n-=4
#         return n
#     if y==0:
#         # f+=1
#         if X==1 or X==4:
#             going=False
#         n=random.randint(2,4)
#         if n>4 : 
#             n-=4
#         return n
#     if y==40:
#         # f+=1
#         if X==2 or X==3:
#             going=False
#         n=random.randint(4,6)
#         if n>4 : 
#             n-=4
#         return n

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
    #inputs to moveProb for:
    #left(0.25,0,0.25,0.5)
    #right(0.25,0.5,0.25,0)
    #up(0.5,0.25,0,0.25)
    #down(0,0.25,0.5,0.25)
    if int(pirate.getID())%2==0:
        if(Xdep==0 and Ydep==0):
            return moveProb(0.25,0,0.25,0.5) #move to(5,35) 
        elif(Xdep==0 and Ydep==39):
            return moveProb(0,0.25,0.5,0.25)      #(35,35,pirate)
        elif(Xdep==39 and Ydep==39):
            return moveProb(0.25,0.5,0.25,0)   #(35,5,pirate)
        elif(Xdep==39 and Ydep==0):
            return moveProb(0.5,0.25,0,0.25)    #(5,5,pirate)
    else:
        if(Xdep==0 and Ydep==0):
            return moveProb(0.5,0.25,0,0.25)    #(35,5,pirate)
        elif(Xdep==0 and Ydep==39):
            return moveProb(0.25,0,0.25,0.5)     #(5,5,pirate)
        elif(Xdep==39 and Ydep==39):
            return moveProb(0,0.25,0.5,0.25)  #(5,35,pirate)
        elif(Xdep==39 and Ydep==0):
            return moveProb(0.25,0.5,0.25,0)   #(35,35,pirate)


v=1

def ActPirate(pirate):
    up = pirate.investigate_up()[0]
    down = pirate.investigate_down()[0]
    left = pirate.investigate_left()[0]
    right = pirate.investigate_right()[0]
    x, y = pirate.getPosition()
    pirate.setSignal("")
    s = pirate.trackPlayers()
    print(pirate.getCurrentFrame())
    print(pirate.getDeployPoint())
    Xdep, Ydep=pirate.getDeployPoint()
    move_x_diag,move_y_diag=getStarting(Xdep,Ydep,pirate)

    # global v # global variable is used to call getStarting function at the start and not in each iteration
    # while v >0:
    #     getStarting(pirate)
    #     print(pirate.getDeployPoint())
    #     v=0

    if up[0:-1] == "island" and down[0:-1] == "island" and right[0:-1] == "island" and left[0:-1] == "island" and int(pirate.getID()) < 8:
        #centre pe chodne ke liye
        px,py=pirate.getPosition()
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

    
    # if (pirate.getTeamSignal() != "" and pirate.getCurrentFrame()>200):
    #     s = pirate.getTeamSignal()
    #     l = s.split(",")
    #     x = int(l[0][1:])
    #     y = int(l[1])
    
    #     return moveTo(x, y, pirate)

    else:
        l = pirate.trackPlayers()
        print(l)
        if 50<pirate.getCurrentFrame()<100: #split yourself
            # if((l[0]=='myCaptured' and l[1]=='myCaptured') or (l[0]=='myCaptured' and l[2]=='myCaptured') or (l[1]=='myCaptured' and l[2]=='myCaptured')):
                # print(f"The pirate {pirate.getID()} is going from {pirate.getPosition()} to {Xdep,Ydep} at time {pirate.getCurrentFrame()} with the index {moveTo(Xdep,Ydep,pirate)}") 
                return moveToQuad(Xdep,Ydep,pirate)
            # if pirate.getID()%2==0:
                    
            #         pirate.moveTo()
                # print(moveTo(Xdep,Ydep,pirate))
        elif 0<pirate.getCurrentFrame()<50:#move diagonally
            # return navigateBoundary(x, y, pirate)
            n=random.randint(move_x_diag,move_y_diag)
            if n>4 : 
                n-=4
            return n
        else:
            return random.randint(1,4)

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
