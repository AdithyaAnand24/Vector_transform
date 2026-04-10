def volfn(vol):
    old_vol = 50
    current_vol = 52*pow(0.5,vol)-2
    return(current_vol)
for i in range(1,470000):
    print(i/10000,'   ', volfn(i/10000))
