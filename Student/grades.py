
def Avg(grades):
    total = 0

    for grade in grades:
        total += grade

    return total / len(grades)


def max(grades):
    highest = grades[0]

    for grade in grades:
        if grade > highest:
            highest = grade

    return highest


def min(grades):
    lowest = grades[0]

    for grade in grades:
        if grade < lowest:
            lowest = grade

    return lowest
