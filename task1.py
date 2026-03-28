def evaluate_polynomial(poly_dict:dict, x:float) -> float:
    out = 0
    poly = ""
    for degree in poly_dict.keys():
        out += poly_dict[degree] * x**degree
        poly = f"{poly_dict[degree]}x^{degree} + " + poly
    print(poly)
    return out

my_poly = {0: -10, 2: 3, 4: 1}
print(evaluate_polynomial(my_poly, 0))