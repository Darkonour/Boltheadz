import math
import matplotlib.pyplot as plt

v=float(input("Enter the initial velocity : "))
theta=float(input("Enter projection angle : "))
alpha=float(input("Enter the inclination angle : "))
print()

if (v>0) and (theta >= 0 and theta <= 90) and (alpha >= 0 and alpha <= 90):
    g=9.81
    rad1=math.radians(theta)
    rad2=math.radians(alpha)

    total_time=(2*v*math.sin(rad1))/(g*math.cos(rad2))
    steps=100
    dt=total_time/steps

    x=[]
    y=[]
    t=0.0

    for i in range(steps + 1):
        x_coordinate = (v*math.cos(rad1)*t)-(0.5*g*math.sin(rad2)*t*t)
        y_coordinate = (v*math.sin(rad1)*t)-(0.5*g*math.cos(rad2)*t*t)

        x.append(x_coordinate)
        y.append(y_coordinate)

        t=t+dt

    plt.plot(x,y)
    plt.title("Rocket Trajectory")
    plt.xlabel("Distance (m)")
    plt.ylabel("Height (m)")
    plt.grid(True)
    plt.show()

else:
    print("Invalid Input")
