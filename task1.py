def evaluate_polynomial(poly_dict:dict, x:float) -> float:
    """

    :param poly_dict: Словник із ключами - степенями доданків многочлена, значеннями - коефіцієнтами при даних доданках
    :param x: Значення змінної для многочлена
    :return: Значення многочлена у точці x
    """
    out = 0
    poly = ""
    max_degree = max(poly_dict.keys())
    for degree in poly_dict.keys():
        out += poly_dict[degree] * x**degree
    #     if degree == 0:
    #         if poly_dict[degree] < 0:
    #             poly = "- " + f"{abs(poly_dict[degree])} " + poly
    #         else:
    #             poly = f"{abs(poly_dict[degree])} " + poly
    #     elif degree == max_degree:
    #         if poly_dict[degree] < 0:
    #             poly = "- " + f"{abs(poly_dict[degree])}x^{degree} " + poly
    #         else:
    #             poly = f"{abs(poly_dict[degree])}x^{degree} " + poly
    #     else:
    #         if poly_dict[degree] < 0:
    #             poly = "- " + f"{abs(poly_dict[degree])}x^{degree} " + poly
    #         else:
    #             poly = "+ " + f"{abs(poly_dict[degree])}x^{degree} " + poly
    # print(poly)
    return out

my_poly = {0: -10, 2: 3, 4: 1}
print(f" f(2) = {evaluate_polynomial(my_poly, 2)}")
print(f" f(-1.5) = {evaluate_polynomial(my_poly, -1.5)}")