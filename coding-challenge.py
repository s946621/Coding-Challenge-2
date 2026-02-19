#Project Euler - 52
#find the smallest positive integer, x, such that 2x, 3x, 4x, 5x, 6x contains the same digits

solution = 0

def if_same_ints(num, num_to_check):
    nstrum = str(num)
    nstrum_check = str(num_to_check)

    if len(nstrum) != len(nstrum_check):
        return False
    
    for y in nstrum_check:
        if y not in nstrum:
            return False
    
    return True

# tested and it works!

def permuted_multiples(num):
    mult_2 = num * 2
    mult_3 = num * 3
    mult_4 = num * 4
    mult_5 = num * 5
    mult_6 = num * 6
    if if_same_ints(mult_2, mult_3) == True and if_same_ints(mult_2, mult_4) == True and if_same_ints(mult_2, mult_5) == True and if_same_ints(mult_2,mult_6) == True:
        return True

for i in range(1,1000000):
    if permuted_multiples(i) != True:
        continue
    else:
        print(i)
