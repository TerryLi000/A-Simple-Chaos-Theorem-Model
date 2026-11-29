import matplotlib #use this to draw thr graph
import math #use the sin cos and pi constant in this package
import numpy as np #use this to solve linear equations in two variables
#use numpy we can calculate the angular accelerations of the two pendulums.
from cmu_graphics import *

# some Physical constants
g = 9.8
m_1 = 1
m_2 = 1000
l_1 = 1
l_2 = 1

# Initial conditions of simulation
#initial angle of two L
theta_1 = math.pi / 2 
theta_2 = math.pi / 2

#The inital angular velocities of the two pendulum rods.
w_1 = 0
w_2 = 0

t=0
dt = 0.001

#this function will return the two angular accelerations
def calculateAccel(theta_1,theta_2,w_1,w_2):

    delta=theta_1-theta_2

    # First equation of motion
    #the coefficient on the left side
    f1_1 = (m_1 + m_2) * l_1
    f1_2 = m_2 * l_2 * math.cos(delta)

    #the right side of our derived equation
    total_1 = -m_2*l_2*w_2**2*math.sin(delta) - (m_1+m_2)*g*math.sin(theta_1)


    #Second equation of motion
    #The coefficients on the left side
    f2_1 = l_1 * math.cos(delta)
    f2_2 = l_2

    #the right side of our derived equation
    total_2 = l_1*w_1**2*math.sin(delta) - g*math.sin(theta_2)

    # Store the coefficients of the two unknown angular accelerations
    # in a 2D NumPy array, where each row represents one equation
    Left = np.array([[f1_1, f1_2], [f2_1, f2_2]])

    # Store the right-hand-side values of the two equations in a 1D NumPy array.
    Right = np.array([total_1, total_2])

    # Solve the system of two linear equations like
    # ax + by = c
    # dx + ey = f
    #x and y would represent the two unknown angular accelerations.
    a_1,a_2=np.linalg.solve(Left, Right)

    return a_1,a_2



# Create the scene using cmu graphic
def onAppStart(app):
    app.setMaxShapeCount(100000) #set a very high limit for the shape so it can keeps running
    #since we need to draw the path, so we need more shapes for this



    # Store the initial angles and angular velocities stuff to the class app
    app.theta_1 = theta_1
    app.theta_2 = theta_2
    app.w_1 = w_1
    app.w_2 = w_2

    app.t = 0
    app.stepsPerSecond = 50 #set the number of times onStep() is called per second

    # The position of the fixed pivot
    app.cx = 400
    app.cy = 300

    app.trajectory = [] #store the trajectory that it passed, and draw this trajectory

def redrawAll(app):
    # Calculate the position of the first ball
    x_1 = app.cx + l_1 * math.sin(app.theta_1)*100
    y_1 = app.cy + l_1 * math.cos(app.theta_1)*100

    # Calculate the position of the second ball
    x_2 = x_1 + l_2 * math.sin(app.theta_2)*100
    y_2 = y_1 + l_2 * math.cos(app.theta_2)*100

    # Draw the two rods
    drawLine(app.cx, app.cy, x_1, y_1)
    drawLine(x_1, y_1, x_2, y_2)

    # Draw the pivot and the two balls
    drawCircle(app.cx, app.cy, 5, fill='black') #fixed pivot
    drawCircle(x_1, y_1, 12, fill='red') #ball1
    drawCircle(x_2, y_2, 12, fill='blue') #ball2

    drawLabel('Double Pendulum', 400, 30, size=24) #title
    drawLabel(f'Time: {int(app.t)} s', 400, 60) #show the time 

    #draw the path of the second ball.
    for i in range(len(app.trajectory)-1):
        x1, y1 = app.trajectory[i]
        x2, y2 = app.trajectory[i+1]
        drawLine(x1, y1, x2, y2, fill='Blue', lineWidth=1)

def onStep(app):
    for i in range(20):
        a_1, a_2 = calculateAccel(app.theta_1, app.theta_2, app.w_1, app.w_2) #get the accel every step

        #update the angular velocities
        app.w_1 += a_1*dt
        app.w_2 += a_2*dt

        #update the angles
        app.theta_1 += app.w_1*dt
        app.theta_2 += app.w_2*dt

        #update the time
        app.t += dt

        # calculate and record the position of the second ball
        x_1 = app.cx + l_1*math.sin(app.theta_1)*100
        y_1 = app.cy + l_1*math.cos(app.theta_1)*100
        x_2 = x_1 + l_2*math.sin(app.theta_2)*100
        y_2 = y_1 + l_2*math.cos(app.theta_2)*100
        app.trajectory.append((x_2, y_2))



runApp(width=800, height=600) 











