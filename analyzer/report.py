import csv


def generate_report(summary, system_info, filepath):
    with open(filepath, 'a', newline='') as file :
        writer = csv.writer(file)
        writer.writerow("--------------------------REPORT------------------------------------------")
        writer.writerow(summary)
        writer.writerow("------------------------INFO SYSTEM---------------------------------------")
        writer.writerow(system_info)



