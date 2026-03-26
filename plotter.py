import matplotlib
matplotlib.use('TkAgg')

import numpy as np
import matplotlib.pyplot as plt
import csv

# NACA 4 series
    # The first digit is  camber (1/100th of chord)
    # Second digit - Location of max camber (1/10th of c)
    # 3rd and 4th digits - Max thickness in (1/100 of c)

def thickness(x, max_thickness):
    # Thickness formula
    return (max_thickness / 0.2) * (
    0.2969 * np.sqrt(x)
    - 0.1260 * x
    - 0.3516 * x**2
    + 0.2843 * x**3
    - 0.1015 * x**4)

def camber(x,m,p):

    # y_c = (m/p²) * (2px - x²)  When x < p
    #y_c = (m/(1-p)²) * (1 - 2p + 2px - x²) When x >= p
    #dyc_dx = (2m/p²) * (p - x) When x < p
    #dyc_dx = (2m/(1-p)²) * (p - x)  When x >= p

    y_c = np.where (x<p, ((m/p**2) * (2*p*x - x**2)),((m/((1-p)**2)) * (1 - (2*p) + (2*p*x) - x**2)) )
    dyc_dx = np.where(x < p, ((2*m)/p**2) * (p -x) , ((2*m)/((1-p)**2) * (p - x)))

    return y_c, dyc_dx
        
def airfoil_coordinates(x,max_camber,camber_location,t):

    y_t = thickness(x, t)
    y_c, dyc_dx = camber(x, max_camber, camber_location)
    theta = np.arctan(dyc_dx)

    x_upper = x - y_t * np.sin(theta)
    y_upper = y_c + y_t * np.cos(theta)
    x_lower = x + y_t * np.sin(theta)
    y_lower = y_c - y_t * np.cos(theta) 

    return x_upper, y_upper, x_lower, y_lower

def csvfile(x_upper, y_upper, x_lower, y_lower, naca):

    data = x_upper, y_upper, x_lower, y_lower, naca

    with open(f'NACA_{naca}.csv', mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['x_upper', 'y_upper', 'x_lower', 'y_lower'])
        for row in zip(x_upper, y_upper, x_lower, y_lower):
            writer.writerow(row)

def airfoil_plot(x_upper, x_lower, y_upper, y_lower, naca,y_c,x,y_t):

    fig, (plot1, plot2) = plt.subplots(2, 1)

    plot1.plot(x_upper, y_upper, label='Upper surface')
    plot1.plot(x_lower, y_lower, label='Lower surface') 
    plot1.plot(x, y_c, 'g--', label = 'Camberline')
    plot1.set_aspect('equal')
    plot1.legend() 
    plot1.set_title(f'NACA {naca}')
    plot1.set_xlabel('x/c')
    plot1.set_ylabel('y/c')

    plot2.plot(x, y_t, 'b--', label = 'Thickness')
    plot2.set_title(f'NACA {naca}')
    plot2.set_xlabel('x/c')
    plot2.set_ylabel('y/c')
    plot2.set_aspect('equal')
    plot2.legend()

    plt.tight_layout()
    plt.savefig(f'NACA {naca}.png')
    plt.show()


def main():

    while True:
        naca = input("Enter the 4 digit NACA series : ")
        if(naca.isdigit() and len(naca) == 4 ):
         naca = int(naca)
         break
        print("Invalid Number")

    max_camber = int((naca / 1000))/100
    camber_location = (int((naca / 100)) %10)/10
    max_thickness = (naca % 100) / 100 

    x = np.linspace(0,1,100)
#print(thickness(x,max_thickness))
#print(camber(x,max_camber,camber_location))
#print(airfoil_coordinates(x,max_camber,camber_location,max_thickness))
    x_upper, y_upper, x_lower, y_lower = airfoil_coordinates(x, max_camber, camber_location, max_thickness)
    y_c, _ = camber(x, max_camber, camber_location)
    y_t = thickness(x, max_thickness)

    choice = input("Do you want to save the coordinates in a new file (y/n)? ")
    if(choice == 'y'):
        csvfile(x_upper, y_upper, x_lower, y_lower, naca)
        print("File Saved")
    else:
        print("Plotting without saving the coordinates ")

    airfoil_plot(x_upper, x_lower, y_upper, y_lower,naca,y_c,x,y_t)    
    
if __name__ == '__main__': main()
