#!/usr/bin/python3
def print_last_digit(number):
    l_d = number % 10
    n_n = -(abs(number) % 10)
    if number > 0:
        return(l_d)
        print(l_d, end="")
    else:
        return(n_n)
        print(n_n, end="")
