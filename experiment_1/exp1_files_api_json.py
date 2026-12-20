import csv
import json
import requests

SUBJECTS = ["maths", "physics", "chemistry", "english", "computer"]
API_URL = "https://jsonplaceholder.typicode.com/posts"

def read_students(path):
    students = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            for subject in SUBJECTS:
                row[subject] = int(row[subject])
            students.append(row)
    return students

def calculate_total(student):
    return sum(student[subject] for subject in SUBJECTS)


def assign_grade(percentage):
    if percentage >= 90:
        return "O"
    elif percentage >= 80:
        return "A+"
    elif percentage >= 70:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 50:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"


def process_students(students):
    results = []
    for s in students:
        total = calculate_total(s)
        percentage = round(total / 500 * 100, 2)
        results.append({
            "roll_no": s["roll_no"],
            "name": s["name"],
            "marks": {sub: s[sub] for sub in SUBJECTS},
            "total": total,
            "percentage": percentage,
            "grade": assign_grade(percentage),
        })
    return results

def fetch_api_data(url, fallback_file):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        print("Data fetched from API")
        return response.json()
    except requests.RequestException:
        print("API not available, using sample JSON file")
        with open(fallback_file, encoding="utf-8") as f:
            return json.load(f)

def combine(results, api_data):
    combined = []
    for student, post in zip(results, api_data):
        record = dict(student)
        record["supplementary"] = {
            "post_id": post["id"],
            "post_title": post["title"],
        }
        combined.append(record)
    return combined


def save_json(data, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
    print("Saved to", path)

def main():
    students = read_students("students.csv")
    results = process_students(students)
    api_data = fetch_api_data(API_URL, "sample_posts.json")
    combined = combine(results, api_data)

    print("Roll  Name      Total  %      Grade")
    print("-" * 36)
    for r in combined:
        print(f"{r['roll_no']:<6}{r['name']:<10}{r['total']:<7}{r['percentage']:<7}{r['grade']}")

    save_json(combined, "combined_result.json")


main()