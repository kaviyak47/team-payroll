
def calculate_gross_salary(basic_pay, allowances, bonus):
    gross_salary = basic_pay + allowances + bonus
    return gross_salary


def calculate_net_salary(basic_pay, allowances, bonus, tax, deductions):
    gross_salary = basic_pay + allowances + bonus
    net_salary = gross_salary - tax - deductions
    return net_salary
