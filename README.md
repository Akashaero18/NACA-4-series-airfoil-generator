markdown
# NACA 4-Digit Airfoil Generator

A Python tool that calculates and visualizes the geometry of NACA 4-digit series airfoils based on standard aerodynamic equations.

## What it does
This script takes a 4-digit NACA code as input and:
1. Calculates the **Camberline** and **Thickness Distribution**.
2. Generates the coordinates for the **Upper and Lower surfaces**.
3. Plots the resulting airfoil shape using Matplotlib.
4. Optionally exports the coordinates to a **CSV file**.

## How to Run
1. Ensure you have Python installed.
2. Install dependencies:
   ```bash
   pip install numpy matplotlib
3. Then run the code!

Inputs

NACA Code: A 4-digit integer (e.g., 2412).
1st digit: Max camber (% of chord).
2nd digit: Position of max camber (10ths of chord).
3rd & 4th digits: Max thickness (% of chord).

Outputs

Plots: A visual representation of the airfoil and its thickness distribution.
CSV Data: A file named NACA_XXXX.csv containing the coordinates for the upper and lower surfaces.  