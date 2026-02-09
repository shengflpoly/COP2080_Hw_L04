def processLine():
    data = ''
    while data != 'Q' :
        data = input("Enter any key to start or Q to quit: ").upper( )
        if data == 'Q':
            break
        letterInput = ""
        validGrade = ['A', 'A-', 'B+', 'B', 'B-', 'C+', 'C', 'C-', 'D+', 'D', 'D-', 'F']
        #validation = True
        while True:
            letterInput = input("Enter 4 letter grades(range from A to F) seperated by $ sign: ").upper()
            letterInput = letterInput.split('$')
            validation = True
            for item in letterInput:
                if item not in validGrade:
                    validation = False
                    break
            if len(letterInput) != 4:
                print("It has to be 4 letter grades seperated by $ sign")
                continue
            if validation == True:
                break
            if validation == False:
                print("invalid inputs")

        letterInput.sort()
        lowest, gradeAfter = lowestGrade(letterInput)
        calculatedAverage = averageCompute(gradeToNumber(gradeAfter))
        finalGrade = weightedLogic(calculatedAverage)
        finalLetter = numberToGrade(finalGrade)
        return letterInput, lowest, finalGrade, finalLetter

def asciiOutput(initial, lowest, average, final):
    print("----------------------------------------")
    print("|\tGRADE\tREPORT\tSUMMARY\t\t|")
    print("----------------------------------------")
    print(f"|Grades Entered: {initial}\t|")
    print(f"|Lowest Grades Dropped: {lowest}\t\t|")
    print(f"|Calculated Average: \t{average}\t\t|")
    print(f"|Final Letter Grade: \t{final}\t\t|")
    print("----------------------------------------")


def lowestGrade(grade):
    lowestGrade = grade[3]
    return lowestGrade, grade[:3]


def gradeToNumber(grade):
    gradeList = []
    for item in grade:
        if item == 'A':
            gradeList.append(4)
        if item == 'A-':
            gradeList.append(3.67)
        if item == 'B+':
            gradeList.append(3.33)
        if item == 'B':
            gradeList.append(3)
        if item == 'B-':
            gradeList.append(2.67)
        if item == 'C+':
            gradeList.append(2.33)
        if item == 'C':
            gradeList.append(2)
        if item == 'C-':
            gradeList.append(1.67)
        if item == 'D+':
            gradeList.append(1.33)
        if item == 'D':
            gradeList.append(1)
        if item == 'D-':
            gradeList.append(0.67)
        if item == 'F':
            gradeList.append(0)
    return gradeList

def averageCompute(grade):
    total = 0.0
    for item in grade:
        total += item
    return total/len(grade)

def weightedLogic(grade):
    if grade <= 2.67:
        return grade + 0.25
    else:
        return grade
    
def numberToGrade(grade):
    if grade >= 4:
        return 'A'
    if grade >= 3.67:
        return 'A-'
    if grade >= 3.33:
        return 'B+'
    if grade >= 3:
        return 'B'
    if grade >= 2.67:
        return 'B-'
    if grade >= 2.33:
        return 'C+'
    if grade >= 2:
        return 'C'
    if grade >= 1.67:
        return 'C-'
    if grade >= 1.33:
        return 'D+'
    if grade >= 1:
        return 'D'
    if grade >= 0.67:
        return 'D-'
    else:
        return 'F'
    