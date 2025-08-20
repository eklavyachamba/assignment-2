#Name-Eklavya Chauhan
#Roll No- 2311067
#Assignment 2
from mylib import GaussJordan # Importing GaussJordan class from mylib.py

# Ques 1
gj1 = GaussJordan("matrices1.txt")   # load equations from file
solution1 = gj1.solve()              # perform Gauss-Jordan and print steps
print("Final Solution for Ques1:", solution1)
 
# Ques 2
gj2 = GaussJordan("matrices2.txt")   # load equations from file
solution2 = gj2.solve()              # perform Gauss-Jordan and print steps
print("Final Solution for Ques 2:", solution2)