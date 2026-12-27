import csv
import json

from statistics import mean, median, pvariance, pstdev
from pathlib import Path

INPUT_FILE = Path("students.csv")

OUTPUT_DIR = Path("sample_outputs")

CLEANED_FILE = OUTPUT_DIR / "students_cleaned.csv"
REPORT_FILE = OUTPUT_DIR / "student_report.json"

SUBJECTS = [
    "mathematics",
    "statistics",
    "computer_science",
    "english"
]

def calculate_average(number):
    if len(number) == 0:
        raise ValueError("CANNOT calculate average of EMPTY DATA")
    return round(mean(number),2)

def load_data(file_path):
    students = []
    seen_ids = set()
    invalid_rows = 0
    duplicate_rows = 0

    with open(file_path, "r",newline="",encoding="utf-8") as file:
        reader = csv.DictReader(file)

        required_fields = ["student_id","name"] + SUBJECTS

        if not reader.fieldnames or any(
            field not in reader.fieldnames for field in required_fields 
        ):
            raise ValueError("Required CSV Columns are missing")
        
        for row_number, row in enumerate(reader, start=2):
            try:
                student_id = (row.get("student_id") or "").strip()
                name = (row.get("name") or "").strip()

                if not student_id or not name:
                    raise ValueError("Student ID or Name Missing")
                if not student_id.isdigit():
                    raise ValueError("only integral student ids are accepted")
                if student_id in seen_ids:
                    duplicate_rows += 1
                    print(f"duplicate row detected at Row Number : {row_number}")
                    continue

                marks = {}
                for subject in SUBJECTS:
                    mark = float(row[subject])

                    if not (0 <= mark <= 100):
                        raise ValueError(f"Invalid Marks in {subject}")
                    
                    marks[subject] = mark

                seen_ids.add(student_id)

                student_average = calculate_average(list(marks.values()))

                result = "Pass" if all(marks[subject]>=40 for subject in SUBJECTS) else "Fail"

                student = {
                    "student_id":student_id,
                    "name":name,
                    **marks,
                    "average":student_average,
                    "result":result
                }

                students.append(student)

            except (ValueError,TypeError) as error:
                invalid_rows += 1
                print(f"invalid Record skipped at row {row_number} : {error}")

    return{
        "students":students,
        "invalid_rows":invalid_rows,
        "duplicate_rows":duplicate_rows
    }

def analyze_subject(students,subject):
    scores = [student[subject] for student in students]

    if len(scores) == 0:
        raise ValueError("No Valid Data")
    return {
        "mean":round(mean(scores),2),
        "median":median(scores),
        "variance":round(pvariance(scores),2),
        "standard deviation":round(pstdev(scores),2),
        "maximum marks":max(scores),
        "minimum marks":min(scores)
    }

def write_cleaned_data(students,file_path):
    fieldnames = [
        "student_id",
        "name"
        ] + SUBJECTS + [
            "average",
            "result"
        ]
    
    sorted_students = sorted(
        students,
        key=lambda student: int(student["student_id"])
    )

    with open(file_path,"w",newline="",encoding="utf-8") as file:
        writer = csv.DictWriter(file,fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(sorted_students)

def generate_report(data):
    students = data["students"]

    if len(students) == 0:
        raise ValueError("NO VALID Students available for analysis")

    topper = max(
        students,
        key= lambda student: student["average"]
    )

    passed = 0
    failed = 0
    for student in students:
        if student["result"] == "Fail":
            failed += 1
        else:
            passed += 1
    subject_statistics = {}
    for subject in SUBJECTS:
        subject_statistics[subject] = analyze_subject(students,subject)

    class_average = round(mean([student["average"] for student in students]),2)

    report = {
        "total_valid_students":len(students),
        "invalid_rows_skipped":data["invalid_rows"],
        "duplicate_rows_skipped":data["duplicate_rows"],
        "class_average":class_average,
        "passed_students":passed,
        "failed_students":failed,

        "topper":{
            "student_id":topper["student_id"],
            "name":topper["name"],
            "average":topper["average"]
        },

        "subject_statistics":subject_statistics
    }

    return report

def save_report(report,file_path):
    with open(file_path,"w",encoding="utf-8") as file:
        json.dump(report,file,indent=4)

def additional_info(students,report):
    print("\n----FAILED STUDENTS----")
    failed_students = [student["name"] for student in students if student["result"] == "Fail"]
    print(failed_students)
    
    minimum_average = min([student["average"] for student in students])
    student_with_min_average = [student["name"] for student in students if student["average"] == minimum_average]
    print(f"\nstudent with minimum average is {student_with_min_average} with average of {minimum_average}")

    subject_with_max_average = max(
        SUBJECTS, key= lambda subject : report["subject_statistics"][subject]["mean"]
    )
    print("\nSubject With Maximum Average",subject_with_max_average)

def get_student_record(students,student_id):
    for student in students:
                if student["student_id"] == student_id:
                    return student
                    
    return None

def overwrite_perms(output_files):
    existing_files = [file for file in output_files if file.exists()]
    if not existing_files:
        return True
    print(f"\nfile {existing_files} exists")
    choice = input("\n do you want to overwrite files(y/n): ")
    return choice.strip().lower() in ("yes","y")
    
def main():
    try:
        data = load_data(INPUT_FILE)

    except FileNotFoundError:
        print("Input CSV File NOT FOUND")
        return
    except ValueError as error:
        print("CSV Format ERROR:",error)
        return

    students = data["students"]

    if not students:
        print("NO valid Student Record")
        return

    output_files = [CLEANED_FILE,REPORT_FILE]
    if not overwrite_perms(output_files):
        print("Report Generation Cancelled")
        print("---------xxxxxxxx-----------")
        return
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    write_cleaned_data(students, CLEANED_FILE)
    report = generate_report(data)
    save_report(report, REPORT_FILE)

    additional_info(students,report)

    print("\n----OUTPUT----")

    print("Output CSV file Saved:", CLEANED_FILE)
    print("Output json file Saved:",REPORT_FILE)

    student_id_of_student_to_find = input(
        "\nEnter student ID: "
    ).strip()
    record = get_student_record(students,student_id_of_student_to_find)
    if record is None:
        print("Student Record NOT FOUND")
    else:
        print("Record of the Student with Given Id:\n",record)

if __name__=="__main__":
    main()
