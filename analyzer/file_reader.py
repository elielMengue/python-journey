def read_log_file(filepath):
    data = []
    with open(filepath, "r") as file :
        content = file.readlines()

        for line in content :
            data.append(line.strip())
    return data

