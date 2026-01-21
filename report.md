# File Collection Report

Generated: 2026-01-21 14:20:12

Base folder: `C:\Users\mengu\PycharmProjects\PythonProject`

## Folder Structure

```
📄 main.py
📁 analyzer
  📄 __init__.py
  📄 file_reader.py
  📄 log_parser.py
  📄 report.py
  📄 system_checker.py
📁 logs
  📄 sample.log
```

## File Contents

### 1. main.py

```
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

```

---

### 2. analyzer\file_reader.py

```
def read_log_file(filepath):
    data = []
    with open(filepath, "r") as file :
        content = file.readlines()

        for line in content :
            data.append(line.strip())
    return data


```

---

### 3. analyzer\log_parser.py

```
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





```

---

### 4. analyzer\report.py

```
import csv


def generate_report(summary, system_info, filepath):
    with open(filepath, 'a', newline='') as file :
        writer = csv.writer(file)
        writer.writerow("--------------------------REPORT------------------------------------------")
        writer.writerow(summary)
        writer.writerow("------------------------INFO SYSTEM---------------------------------------")
        writer.writerow(system_info)




```

---

### 5. analyzer\system_checker.py

```
import subprocess

def check_output():

    result = subprocess.run(["df", "-h","/",], capture_output=True, text=True, shell=True)
    try:
        if result.returncode != 0:
            print("An error occured : {}".format(result.stderr))

        elif result.stdout == 1 :
            print("code run successfully : {}".format(result.stdout))
        else:
            print("Output : {}".format(result.stdout))
    except FileNotFoundError:
        print("An error occured : {}".format(result.stderr))


```

---

### 6. analyzer\__init__.py

```

```

---

### 7. logs\sample.log

```
INFO    2026-01-13 08:00:05 Auth-Service User 'admin' login successful from IP 192.168.1.50
ERROR   2026-01-13 08:15:22 Database-Module Connection timeout: unable to reach postgres-db-01
WARNING 2026-01-13 08:30:10 Monitor-Tool CPU usage exceeded 85% on Node-A
INFO    2026-01-13 09:12:44 Backup-Service Daily backup started successfully
ERROR   2026-01-13 09:45:12 Storage-Manager Disk space critical: less than 2% remaining on /var/log
DEBUG   2026-01-13 10:00:01 System-Cron Garbage collection executed in 150ms
INFO    2026-01-13 10:20:33 Web-Server Incoming request: GET /api/v1/status - 200 OK
WARNING 2026-01-13 11:05:19 Load-Balancer High latency detected on backend-server-03
ERROR   2026-01-13 11:30:45 Payment-Gateway SSL Handshake failed with provider 'Stripe'
INFO    2026-01-13 12:00:00 Auth-Service User 'jdoe' logout successful
CRITICAL 2026-01-13 12:15:10 Kernel-Panic Unexpected reboot detected on Server-04
INFO    2026-01-13 13:40:22 Update-Manager Checking for system updates...
WARNING 2026-01-13 14:10:05 Mail-Server Outbound queue size reaching threshold (500+ emails)
ERROR   2026-01-13 14:55:33 File-System Read-only file system detected on /mnt/data
INFO    2026-01-13 15:20:11 Web-Server User 'm smith' updated profile picture
DEBUG   2026-01-13 15:45:00 Auth-Service Cache hit for user session: 88f2-xa92
ERROR   2026-01-13 16:12:18 Network-Daemon DNS resolution failed for 'api.external-service.com'
WARNING 2026-01-13 17:00:45 Security-Audit Multiple failed login attempts for user 'root'
INFO    2026-01-13 17:30:02 Backup-Service Daily backup completed (Size: 4.2GB)
ERROR   2026-01-13 18:05:14 App-Engine OutOfMemoryError: Java heap space
INFO    2026-01-14 01:00:10 System-Cron Weekly maintenance started
DEBUG   2026-01-14 02:15:44 Database-Module Query optimized: SELECT * FROM orders WHERE id=...
ERROR   2026-01-14 04:30:21 Monitoring-Agent Lost heartbeat from Sensor-West-02
WARNING 2026-01-14 07:45:12 Web-Server 404 Not Found: /wp-admin.php (Potential scanning)
INFO    2026-01-14 08:12:33 Auth-Service User 'ksanders' login successful
```

---

