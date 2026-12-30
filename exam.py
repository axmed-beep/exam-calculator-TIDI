def minimum_exam(kr1, kr2, target):
    for exam in range(11):
        if 15 * kr1 + 15 * kr2 + 70 * exam >= 100 * target:
            return exam
    return None
