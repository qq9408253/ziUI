import subprocess
import time


def subprocess_demo():
    allure_cmd = 'allure generate ../reports/result -o ../reports/html --clean'
    subprocess.run(allure_cmd, shell=True)
subprocess_demo()