def calculate_simple_interest(principal, rate, time):
    if principal < 0 or rate < 0 or time < 0:
        raise ValueError("Аргументы должны быть неотрицательными")
    
    return float(principal * rate * time / 100)


def calculate_compound_interest(principal, rate, time, n=1):
    if any(arg < 0 for arg in [principal, rate, time]) or n <= 0 or not isinstance(n, int):
        raise ValueError("Некорректные аргументы")
    
    return float(principal * (1 + rate / (100 * n)) ** (n * time))


def calculate_tax(amount, tax_rate):
    if not (0 <= tax_rate <= 100):
        raise ValueError("Налоговая ставка должна быть от 0 до 100")
    if amount < 0:
        raise ValueError("Сумма должна быть неотрицательной")
        
    return float(amount * tax_rate / 100)