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