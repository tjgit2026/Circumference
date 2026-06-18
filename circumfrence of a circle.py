import math

# 1. Declare the user-defined function with a radius parameter
def calculate_circumference(radius):
    # Calculate circumference using the formula: 2 * pi * r
    circumference = 2 * math.pi * radius
    
    # Use the return keyword to output the result
    return circumference

# 2. Call the function with a sample radius argument (e.g., 5)
circle_radius =  float(input("Enter the circle radius: "))
result = calculate_circumference(circle_radius)

# 3. Use the built-in print function to show the result
# round() limits the output to 2 decimal places
print("The circumference of the circle is:", round(result, 2))
