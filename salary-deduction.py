def final_salary(salary, late, absent):
    if late > 10:
        salary *= 0.9
    elif late > 5:
        salary *= 0.95

    if absent > 2:
        salary *= 0.95

    return int(salary)