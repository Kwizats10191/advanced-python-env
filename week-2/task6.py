def all_eq():
    text = ["ab", "b", "c"]
    max_len = 0

    for s in text:
        if len(s) > max_len:
            max_len = len(s)

    result = []
    for s in text:
        if len(s) < max_len:
            s = s + "_" * (max_len - len(s))
        result.append(s)

    return result


print(all_eq())

