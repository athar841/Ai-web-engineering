from part_b6 import *


def report_card(name, *marks):
    total = sum(marks)
    avg = total / len(marks)
    gr = grade(avg)

    return f"{name}: total {total:,.1f}, average {avg} grade {gr}"


print(report_card("Ayesha", 78, 85, 92))
