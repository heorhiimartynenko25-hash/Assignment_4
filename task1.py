def evaluate_polynomial(poly_dict:dict, x:float) -> float:
    out = 0
    poly = ""
    max_degree = max(poly_dict.keys())
    for degree in poly_dict.keys():
        out += poly_dict[degree] * x**degree
        if degree == 0:
            if poly_dict[degree] < 0:
                poly = "- " + f"{abs(poly_dict[degree])} " + poly
            else:
                poly = f"{abs(poly_dict[degree])} " + poly
        elif degree == max_degree:
            if poly_dict[degree] < 0:
                poly = "- " + f"{abs(poly_dict[degree])}x^{degree} " + poly
            else:
                poly = f"{abs(poly_dict[degree])}x^{degree} " + poly
        else:
            if poly_dict[degree] < 0:
                poly = "- " + f"{abs(poly_dict[degree])}x^{degree} " + poly
            else:
                poly = "+ " + f"{abs(poly_dict[degree])}x^{degree} " + poly
    print(poly)
    return out

my_poly = {0: -10, 2: 3, 4: -1}
print(evaluate_polynomial(my_poly, 0))