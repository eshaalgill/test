# Eshaal Gill 423004826 
def triangle_type_checker(side1,side2,side3): # this function uses the sides that the user inputs to check what type of triangle it is 
    '''this function uses the sides that will be inputted from the user to check what type of triangle is it, if all three sides are equal then the function would return "this is an equilateral triangle", if 2 sides are equal, the function would return "this is an isosceles triangle", and if no sides are equal the function would return "this is a scalene triangle"'''
    if side1==side2 and side2==side3: # if all sides are equal
        return "this is an equilateral triangle!"
    elif side1==side2 or side2==side3 or side1==side3: # icondition for 2 sides are equal
        return "this is an isosceles triangle!" # condition for no sides are equal
    else:
        return "this is a scalene triangle!"

def main(): # this function prompts the user to input the side lengths and then calls the triangle_type_checker function
    ''' so this function will allow the user to enter the 3 sides of the triangle and then evaluate them based on the triangle_type_checker(side1,side2,side3) function and return a response specifying whether it is equilateral, isosceles, or scalene triangle'''
    side1=int(input("enter the length of side 1:")) # user enters first side length
    side2=int(input("enter the length of side 2:")) # user enters second side length
    side3=int(input("enter the length of side 3:")) # user enters third side length
    print(triangle_type_checker(side1,side2,side3)) # we are now calling the function we made earlier 
main()