# Q. write a program which contains different functions, the 1st
# function converts list which was given by the user into a matrix format of 3*3,
# 2nd function will convert the same list into a tuple and find the
# mean, median and the mode and the 3rd function will iterate over this
# two functions and find the gaps fill with null values respectively and gives a
# dictionary format mapped with first to the second function.
import statistics

# Function 1: Convert list into 3x3 matrix
def list_to_matrix(lst):
    
    # Fill missing spaces with None
    while len(lst) < 9:
        lst.append(None)

    # Take only first 9 elements
    lst = lst[:9]

    # Create 3x3 matrix
    matrix = [
        lst[0:3],
        lst[3:6],
        lst[6:9]
    ]

    return matrix


# Function 2: Convert list into tuple and find mean, median, mode
def tuple_statistics(lst):

    # Convert list into tuple
    t = tuple(lst)

    # Remove None values for calculations
    clean_list = [i for i in lst if i is not None]

    # Calculate mean
    mean_value = statistics.mean(clean_list)

    # Calculate median
    median_value = statistics.median(clean_list)

    # Calculate mode
    try:
        mode_value = statistics.mode(clean_list)
    except:
        mode_value = "No unique mode"

    return {
        "tuple": t,
        "mean": mean_value,
        "median": median_value,
        "mode": mode_value
    }


# Function 3: Combine both functions into dictionary
def final_result(lst):

    matrix_output = list_to_matrix(lst.copy())

    stats_output = tuple_statistics(lst)

    result = {
        "matrix": matrix_output,
        "tuple_statistics": stats_output
    }

    return result


# User Input
user_list = list(map(int, input("Enter numbers separated by space: ").split()))

# Calling final function
output = final_result(user_list)

# Printing Output
print("\nFinal Output:\n")
print(output)