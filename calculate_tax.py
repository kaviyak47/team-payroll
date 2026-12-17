
def calculate_monthly_tax(annual_salary, tax_rate):
    monthly_salary = annual_salary / 12
    monthly_tax = monthly_salary * tax_rate / 100
    return monthly_tax


def calculate_annual_tax(annual_salary, tax_rate):
    tax_amount = annual_salary * tax_rate / 100
    return tax_amount
