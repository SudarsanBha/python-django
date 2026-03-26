import lz4.frame


FILE_PATH = "find_match_average_v2.dat.lz4"

SEARCH_LIST = [
    {'a': 862984, 'b': 29105, 'c': 605280, 'd': 678194, 'e': 302120},
    {'a': 20226, 'b': 781899, 'c': 186952, 'd': 506894, 'e': 325696},
]

#Task 1
def task1(search, data):
    lines = data.split('\n')

    header = lines[0].split(',')
    rows = lines[1:]

    for key in search:
        if key not in header:
            raise Exception("Key mismatch")

    value_index = header.index('value')

    for row in rows:
        columns = row.split(',')
        found = True

        for key in search:
            key_index = header.index(key)
            if columns[key_index] != search[key]:
                found = False
                break

        if found:
            return columns[value_index]

    return '-1'


# Task 2
def compute_weighted_average(file_path, search_list):

    total_weighted = 0
    total_weight = 0

    with lz4.frame.open(file_path, mode="rt") as f:

        header = f.readline().strip().split(",")
        col_index = {col: i for i, col in enumerate(header)}

        for search in search_list:
            for key in search:
                if key not in col_index:
                    raise Exception("Key mismatch")

        for line in f:
            row = line.strip().split(",")

            for search in search_list:

                is_match = True
                for key, val in search.items():
                    if row[col_index[key]] != str(val):
                        is_match = False
                        break

                if is_match:
                    value = int(row[col_index["value"]])

                    weight = 20 if value % 2 == 0 else 10

                    total_weighted += value * weight
                    total_weight += weight

    if total_weight == 0:
        return "0.0"

    return f"{(total_weighted / total_weight):.1f}"


if __name__ == "__main__":
    result = compute_weighted_average(FILE_PATH, SEARCH_LIST)
    print(result)         