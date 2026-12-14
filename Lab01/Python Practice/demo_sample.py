import sys

def func_A():
     print('This is func_A')

def func_B():
    print('This is func_B')

def main(args):
    print("Arguments passed to the script:", args)  
    #Arguments passed to the script: ['demo_sample.py', 'a', 'b', 'c']          
    if(args[1]=='a'):
        func_A()

if __name__ == "__main__":
    main(sys.argv)

"""
Exercise:
- Write three functions:
    + cal_sum(a, b) to calculate the sum
    + cal_mul(a, b) to calculate the multiplication
    + cal_exp(a, b) to calculate the exponentiation
- Use sys.argv to:
    + Read operation type (A, B, or C)
    + Read two numeric arguments
    + Call the correct function
    + Print the result
"""
