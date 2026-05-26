import csv, io


def get_csv_bytes(data):
    string_buffer = io.StringIO()
    writer = csv.writer(string_buffer)
    writer.writerows(data)

    csv_string = string_buffer.getvalue()
    return csv_string.encode("utf-8")


def format_r(report, is_test):
    if is_test:
        result = [["User", "Mark"]]
        result[0].extend([f"Question {i} answers" for i in range(1, len(report[0]["answers"]) + 1)])
        for f in range(len(report)):
            result.append([report[f]["user"], report[f]["mark"]])
            result[f + 1].extend(["; ".join(q_a) for q_a in report[f]["answers"]])
        return get_csv_bytes(result)
    else:
        result = [["User"]]
        result[0].extend([f"Question {i} answers" for i in range(1, len(report[0]["answers"]) + 1)])
        for f in range(len(report)):
            result.append([report[f]["user"]])
            result[f + 1].extend(["; ".join(q_a) for q_a in report[f]["answers"]])
        return get_csv_bytes(result)