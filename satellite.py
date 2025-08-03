import random, pgzrun, pyautogui, time

WIDTH, HEIGHT = pyautogui.size()
TITLE = ("Connect the Satellites!")

gamestate="start"
starttime=time.time()
sat = []
next=0
lines=[]
A = random.randint(15,100)
for i in range(A):
    actor=Actor("satellite_icon.png")
    actor.pos=random.randint(50, WIDTH-50),random.randint(50, HEIGHT-50)
    sat.append(actor)

def draw():
    screen.clear()
    '''for i in range(A):
        sat[i].draw()
        print(sat[i].pos)
        screen.draw.text(str(i+1),(sat[i].pos[0]+25,sat[i].pos[1]-45))'''
    for i,v in enumerate (sat):
        v.draw()
        screen.draw.text(str(i+1),(v.pos[0]+25,v.pos[1]-45))
    for i in lines:
        screen.draw.line(i[0],i[1],"blue")
    if next < A:
        totaltime=time.time()-starttime
        screen.draw.text(str(round(totaltime,10)),(10,10),fontsize = 30)
    
        
def on_mouse_down(pos):
    global next
    global lines
    if next < A: # means: not all satellites are connected yet
        if sat[next].collidepoint(pos):
            print(sat[next].pos)#,sat[next-1].pos)
            if next:
                lines.append((sat[next].pos,sat[next-1].pos))
            next += 1
        else:
            lines=[]
            next=0



pgzrun.go()