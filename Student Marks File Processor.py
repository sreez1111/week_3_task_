# Student Marks File Processor

valid_count = 0
invalid_count = 0
total_marks = 0

try:
    file = open("students.txt", "r")
    lines = file.readlines()

    # Empty file check
    if len(lines) == 0:
        raise Exception("Empty file")

    print("Student Records:\n")

    for line in lines:
        try:
            line = line.strip()

            # Check correct format (must contain comma)
            if "," not in line:
                raise ValueError("Incorrect format")

            name, marks = line.split(",")

            # Convert marks to integer
            marks = int(marks)

            print(name, "-", marks)

            total_marks += marks
            valid_count += 1

        except ValueError:
            print("Invalid record skipped ->", line)
            invalid_count += 1

    # Calculate average marks
    if valid_count > 0:
        average = total_marks / valid_count
        print("\nAverage Marks:", average)
    else:
        print("\nNo valid records to calculate average.")

    print("Valid Records:", valid_count)
    print("Invalid Records:", invalid_count)

except FileNotFoundError:
    print("Error: File not found")

except Exception as e:
    print("Error:", e)

finally:
    try:
        file.close()
    except:
        pass
