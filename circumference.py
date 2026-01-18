"""
circumference.py

Simple function to calculate the circumference of a circle.

Usage:
$ python circumference.py
Enter the circle radius: 3
Circumference: 18.85
"""

import math

def circumference(radius: float) -> float:
    """
    Calculate the circumference of a circle given its radius.

    Parameters:
    - radius (float): radius of the circle (must be >= 0)

    Returns:
    - float: circumference = 2 * pi * radius

    Raises:
    - ValueError: if radius is negative
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative.")
    return 2 * math.pi * radius

def main():
    try:
        s = input("Enter the circle radius: ").strip()
        r = float(s)
        c = circumference(r)
        print(f"Circumference: {c:.2f}")
    except ValueError as e:
        print("Invalid input:", e)

if __name__ == "__main__":
    main()