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

