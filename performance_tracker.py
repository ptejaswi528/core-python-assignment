def calculate_average_marks(students):
    average_marks = {}
    if not students:
        return average_marks

    for student_name, marks in students.items():
        if marks:
            average = sum(marks) / len(marks)
            average_marks[student_name] = average
        else:
            average_marks[student_name] = 0
            
    return average_marks

if __name__ == "__main__":
    students_data = {
        "John": [85, 78, 92],
        "Alice": [88, 79, 95],
        "Bob": [70, 75, 80]
    }

    average_marks = calculate_average_marks(students_data)

    formatted_averages = {}
    for name, avg in average_marks.items():
        if avg == int(avg):
            formatted_averages[name] = int(avg)
        else:
            formatted_averages[name] = round(avg, 2)

    top_performer = ""
    if average_marks:
        top_performer = max(average_marks, key=average_marks.get)
    else:
        print("No student data provided.")

    print(f"Average Marks: {formatted_averages}")
    print(f'Top Performer: "{top_performer}"')

