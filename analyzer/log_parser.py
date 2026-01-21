import re
from file_reader import read_log_file

LOG_PATTERN = r"^(INFO|ERROR|WARNING)\s+(\d{4}-\d{2}-\d{2})\s(.+)$"

def parser(lines):
    lines_data = []
    try:

        for line in lines :
            result = re.match(LOG_PATTERN, line)
            if result is not None :
                data_entry = {
                    "level" : result.group(1),
                    "date": result.group(2),
                    "message": result.group(3),
                }
                lines_data.append(data_entry)
        return lines_data
    except ValueError:
        print("An error occured while parsing log file")

def analyse_log(dict_list) :
    error_count = {}

    for data in dict_list :
        level = data.get('level')

        if level not in error_count :
            error_count[level] = 1
        else :
            error_count[level] += 1
    return error_count


file = read_log_file('../logs/sample.log')
print(parser(file))

