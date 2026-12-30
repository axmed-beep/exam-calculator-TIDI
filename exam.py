def minimum_exam(kr1, kr2, target):
    for exam in range(11):
        if 15 * kr1 + 15 * kr2 + 70 * exam >= 100 * target:
            return exam
    return None


def main():
    try:
        kr1 = int(input())
        kr2 = int(input())
        target = int(input())
    except (ValueError, EOFError):
        print("Ошибка ввода")
        return

    if not (0 <= kr1 <= 10 and 0 <= kr2 <= 10 and 0 <= target <= 10):
        print("Ошибка ввода")
        return

    result = minimum_exam(kr1, kr2, target)
    if result is None:
        print("Недостижимо")
    else:
        print(result)


if __name__ == "__main__":
    main()
