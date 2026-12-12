# lenghth_of_the_rectangle=float(input("Enter the lenght of the rectangle "))
# breadth_of_the_rectangle=float(input("Enter the breadth of the rectangle "))
# def area_of_the_rectangle(lenght, breath):
#     result=lenghth_of_the_rectangle*breadth_of_the_rectangle
#     return result
# print(f"The area of the rectangle with lenght {lenghth_of_the_rectangle} and breadth {breadth_of_the_rectangle} is: {area_of_the_rectangle(lenghth_of_the_rectangle, breadth_of_the_rectangle)}")

# radius_of_a_circle=float(input("Enter the radius of the circle "))
# import math
# def area_of_the_circle(radius):
#     result1= radius*math.pi
#     print((f"The area of the circle with radius {radius_of_a_circle} is: {result1}"))
#     result2=2*radius*math.pi
#     print(f"The circumference of the circle with radius {radius_of_a_circle} is: {result2}")
#     return result2
# area_of_the_circle(radius_of_a_circle)

# base_of_the_triangle=float(input("Enter the base of the triangle "))
# height_of_the_triangle=float(input("Enter the height of the triangle "))
# # print(f"The area of the rectangle with base {base} and hight {height} is: {base/2 * height}")
# def area_of_the_triangle(base, height):
#     result= (base_of_the_triangle / 2) * height_of_the_triangle
#     return result
# print(f"The area of the rectangle with base {base_of_the_triangle} and hight {height_of_the_triangle} is: {area_of_the_triangle(base_of_the_triangle, height_of_the_triangle )}")

# side_lenght_of_the_square=float(input("Please enter the side lenght of the square: "))
# def square_perimeter(side_lenght):
#     result=side_lenght * 4
#     return result
# print(f"The perimeter of the square with side lenght {side_lenght_of_the_square} is: {square_perimeter(side_lenght_of_the_square)}")


radius_of_a_circle=float(input("Enter the radius of the circle "))
side_lenght_of_the_square=float(input("Please enter the side lenght of the square: "))
import math
def geometry(radius, side_lenght):
    area_circle=radius**2*math.pi
    circumference_circle= 2*radius*math.pi
    print((f"The area of the circle with radius {radius_of_a_circle} is: {area_circle}"))
    print(f"The circumference of the circle with radius {radius_of_a_circle} is: {circumference_circle}")
    area_square=side_lenght*side_lenght
    parimeter_square=side_lenght*4
    print(f"The perimeter of the square with side lenght {side_lenght} is: {parimeter_square}")
    print(f"The area of the square with side lenght {side_lenght} is: {area_square}")
    if parimeter_square>circumference_circle:
        print("Perimeter square is larger than circumference circle")
    elif circumference_circle>parimeter_square:
        print ("Circumference circle is larger than  Perimeter square")
    if area_square>area_circle:
        print("Area square is larger than area circle")
    elif area_circle > area_square:
        print("Area circle is larger than area square")

geometry(radius_of_a_circle, side_lenght_of_the_square) 











