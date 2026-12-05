def bill(qty,dam):
    return qty*dam

def discount(total,percent =0):
    return total - total*percent/100 -20

b = 20

c = discount(500,10)