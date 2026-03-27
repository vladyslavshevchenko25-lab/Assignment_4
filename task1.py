
my_poly = {0: -10, 2: 3, 4: 1}
# x^4+3x^2-10
x_1 = 2
x_2 = -1.5

def evaluate_polynomial(poly_dict, x):
    result = 0
    for degree, coef in poly_dict.items():
        result += coef * (x ** degree)
    return result

print(evaluate_polynomial(my_poly, x_1))
print(evaluate_polynomial(my_poly, x_2))