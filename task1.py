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
