def exam_result(marks):
    if any(m < 35 for m in marks):
        return "FAIL"
    elif sum(marks)/len(marks) >= 75:
        return "DISTINCTION"
    return "PASS"