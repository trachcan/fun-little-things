from ast import iter_fields
from functools import total_ordering
from math import fabs
from pickle import FALSE
import random

#FIXME List



INT_NumToGess = int(random.randint(0, 100))
INT_NumGessed = 0
Bo_GamePlay = True
INT_HightGess = 100
INT_LowGess = 0
TotalGesses = 0


print("Make a Gess Between 0 and 100")

while Bo_GamePlay == True:

    ST_NumGessed = input()

    # Cheacks to see if what you put in is a whole number
    if ST_NumGessed.isnumeric() == True: 
        INT_NumGessed = int(ST_NumGessed)
    else:
        print("Try a whole Number")
        continue

    if INT_NumGessed > INT_NumToGess: 

        TotalGesses = TotalGesses + 1
        if INT_NumGessed < 100 and INT_NumGessed < INT_HightGess: #pervents the highst number form going up
            INT_HightGess = INT_NumGessed
        else:
            INT_HightGess = INT_HightGess

        print("Number is to Hight")
        print("Try Again")
        print("The Number is between", INT_LowGess, "and", INT_HightGess)

    elif INT_NumGessed == INT_NumToGess:

        TotalGesses = TotalGesses + 1
        print("You Gessed Right")
        Bo_GamePlay = FALSE
        print('Number of Gesses:', TotalGesses)

    elif INT_NumGessed < INT_NumToGess:

        TotalGesses = TotalGesses + 1
        if INT_NumGessed > 0 and INT_NumGessed > INT_LowGess: #pervents the lowest number from going down
            INT_LowGess = INT_NumGessed
        else:
            INT_LowGess = INT_LowGess

        print("Number is to Low")
        print("Try Again")
        print("The Number is between", INT_LowGess, "and", INT_HightGess)

    else:
        print("ERROR 1")
        print("RESTART")

input()
