#!/usr/bin/python3
def print_last_digit(number):
    l_d = number % 10
    n_n = -(abs(number) % 10)
    if number > 0:
        print(l_d, end="")
        return(l_d)
        
    else:
        print(n_n, end="")
        return(n_n)
        
