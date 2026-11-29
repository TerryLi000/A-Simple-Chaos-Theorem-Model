import math
import numpy as np
import matplotlib.pyplot as plt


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


def updateState(state):
    # get the angles and angular velocities from the state array 
    theta_1 = state[0]
    theta_2 = state[1]
    w_1 = state[2]
    w_2 = state[3]

    a_1, a_2 = calculateAccel(theta_1, theta_2, w_1, w_2)

    #update the angular velocities
    w_1 += a_1 * dt
    w_2 += a_2 * dt

    #update the angles
    theta_1 += w_1 * dt
    theta_2 += w_2 * dt

    return np.array([theta_1, theta_2, w_1, w_2])


def calculateDistance(state_1, state_2): #this state 1 2 will receive the array from updateState function
    
    difference = state_2 - state_1
    
    #characteristic time, which has units of seconds
    tau = math.sqrt(l_1/g)

    # To calculate the Lyapunov exponent, we need to measure the separation between two pendulum systems in phase space

    # angular position and angular velocity have different unit,so we multiply the angular velocity differences by tau
    difference[2] *= tau
    difference[3] *= tau

    # Calculate the magnitude of the difference vector. the norm in numpy can do this
    #this distance will be used as D(t) in the Lyapunov exponent formula.
    return np.linalg.norm(difference)

def calculateLyapunov(massRatio):   
    global m_2
    #Set the mass ratio for this experiment
    m_2 = m_1 * massRatio

    epsilon = 0.000001 #the difference between now and next state

    state_1 = np.array([theta_1, theta_2, w_1, w_2])
    state_2 = np.array([theta_1+epsilon, theta_2, w_1, w_2])

    initDis = calculateDistance(state_1, state_2) #calculate the initial separation

    t=0
    dt = 0.001
    # simulate double pendulums for 10 seconds
    while t < 10:
        state_1 = updateState(state_1)
        state_2 = updateState(state_2)
        t += dt

    #the final separation
    finalDis = calculateDistance(state_1, state_2)

    # calculate the Lyapunov exponent
    result = math.log(finalDis/initDis)/t #this is the lamda=1/t*ln(D(t)/D(0)) formula for the Lyapunov
    return result



test = [0.01, 0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 50, 100, 1000,3000,6000,9000,10000,12000,14000,15000,20000,30000,40000]

results = []
for ratio in test:
    result = calculateLyapunov(ratio) #calculate the Lyapunov for each ratio
    results.append(result)

plt.scatter(test, results)
plt.plot(test, results)

plt.xlabel("Mass Ratio (m2/m1)")
plt.ylabel("Lyapunov Exponent")

plt.grid()
plt.show()
    