import requests
import matplotlib.pyplot as plt

# API configuration
API_URL = "https://api.slingacademy.com/v1/sample-data/files/student-scores.json"

SUBJECTS = [
    "math_score",
    "history_score",
    "physics_score",
    "chemistry_score",
    "biology_score",
    "english_score",
    "geography_score"
]

# STEP 1: Fetch student records from API
def fetch_student_data():
    response = requests.get(API_URL, timeout=60)
    response.raise_for_status()

    students = response.json()

    if not isinstance(students, list) or not students:
        raise ValueError("Unexpected API response. Student list not found.")

    return students


# STEP 2: Calculate each student's average
def calculate_averages(students):
    results = []

    for student in students:
        name = f"{student['first_name']} {student['last_name']}"

        scores = [
            student[field]
            for field in SUBJECTS
            if isinstance(student.get(field), (int, float))
        ]

        if scores:
            average = sum(scores) / len(scores)
            results.append((name, average))

    return results

# STEP 3: Display the average scores
def display_results(results):
    print("\nStudent Average Scores")
    print("-" * 40)

    for name, average in results[:10]:
        print(f"{name}: {average:.2f}")

    overall_average = sum(avg for _, avg in results) / len(results)

    print("-" * 40)
    print(f"Overall Average: {overall_average:.2f}")

# STEP 4: Create a bar chart
def create_chart(results):
    chart_data = results[:10]

    names = [name for name, average in chart_data]
    averages = [average for name, average in chart_data]

    plt.figure(figsize=(12, 6))
    plt.bar(names, averages)

    plt.xlabel("Student Names")
    plt.ylabel("Average Score")
    plt.title("Student Average Test Scores")

    plt.xticks(rotation=45, ha="right")
    plt.ylim(0, 100)

    plt.tight_layout()
    plt.savefig("student_scores_chart.png")
    plt.show()



def main():
    try:
        students = fetch_student_data()
        print(f"Successfully fetched {len(students)} student records.")

        results = calculate_averages(students)

        if not results:
            raise ValueError("No valid student scores found.")

        display_results(results)
        create_chart(results)

        print("\nChart saved as student_scores_chart.png")

    except requests.RequestException as e:
        print("API error:", e)

    except (ValueError, KeyError) as e:
        print("Data error:", e)


if __name__ == "__main__":
    main()
