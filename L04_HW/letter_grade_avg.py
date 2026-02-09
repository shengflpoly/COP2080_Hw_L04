from grade_compute import *

def main():
    result = processLine()
    if result is None:
        print("program terminated")
    initial, lowest, average, final = result
    asciiOutput(initial, lowest, average, final)
main()