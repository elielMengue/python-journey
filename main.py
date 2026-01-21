from analyzer.file_reader import read_log_file
from analyzer.log_parser import parser, analyse_log
from analyzer.system_checker import check_output
from analyzer.report import generate_report



def main():
    log = read_log_file('./logs/sample.log')
    parse_log = parser(log)
    analyse = analyse_log(parse_log)
    system_info = check_output()

    report = generate_report(analyse, system_info, "report.csv")


if __name__ == "__main__":
    main()
