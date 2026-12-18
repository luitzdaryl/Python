def list_evaluator(num_1, num_2, operation):
    # YOUR CODE starts here!
    
    if operation == "add":
        result = num_1 + num_2
    elif operation == "subtract":
        result = num_1 - num_2
    elif operation == "multiply":
        result = num_1 * num_2
    elif operation == "divide":
        if num_2 != 0:
            result = num_1 / num_2
        else:
            result = "Error: Division by zero"
    elif operation == "power":
        result = num_1 ** num_2
    elif operation == "modulo":
        if num_2 != 0:
            result = num_1 % num_2
        else:
            result = "Error: Division by zero"
    elif operation == "whole-division":           
        if num_2 != 0:
            result = num_1 // num_2
        else:
            result = "Error: Division by zero"
    else:
        result = "Error: Invalid operation"
    
    # YOUR CODE ENDS here!
    return result 

if __name__ == "__main__":
    num_1 = float(input())
    num_2 = float(input())
    operation = str(input())
    
    result = list_evaluator(num_1, num_2, operation)
    print(result)