def process_scores(student):
    averages_scores_dict= {}
    for key, value in student.items():
        if len(value) > 0:
            averages = sum(value) / len(value)
            averages = round (averages,2)
            averages_scores_dict[key] = averages
    return averages_scores_dict


def classify_grades(averages):
    grades_dict = {}
    grade =()
    for key, value in averages.items():
        if value >= 90:
            grades = "A"
        elif value >= 75 and value <=89:
            grades = "B"
        elif value >= 60 and value <=74:
            grades = "C"
        else:
            value < 60
            grades = "F"
        grades_dict[key] = (value,grades)       
    return grades_dict



def generate_report(classified, passing_avg=70):
    status = " "
    n_passed = 0
    print("=========== Student Grade Report ===========")
    for key, value in classified.items():
        (average, grade) = value
        if average > passing_avg:
            status = "PASS"
            n_passed+=1
        else:
            status = "FAIL"
        print(f"{key:<15}  | Avg: {average:<10} | Grade: {grade:<5} | Status: {status:<5}")
    print("==============================================")
    print(f"Total students : {len(classified)}")
    print(f"Passed         : {n_passed}")
    print(f"Failed         : {len(classified)-n_passed}")
    return


def main():
    averages = process_scores({"raj": [90,85,40,80,95], "ravi": [80,60,50,35,55]})
    grades = classify_grades(averages)
    generate_report(grades)   
if __name__=="__main__":
