from ..Part_B.part_b6 import grade


def report_card(name, *marks):
    total = sum(marks)
    avg = total / len(marks)
    gr = grade(avg)

    return f"{name}: total {total}, average {avg}, grade {gr}"


print(report_card("Ayesha", 78, 85, 92))
