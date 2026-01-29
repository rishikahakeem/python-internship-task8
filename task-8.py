

try:

    file = open("data.txt", "w")
    user_data = input("Enter some text: ")
    file.write(user_data)
    file.close()   

    print("\nData written successfully.")
    file = open("data.txt", "r")
    print("\nFile Contents:")
    print(file.read())
    file.close()
    file = open("data.txt", "a")
    file.write("\nThis is appended text.")
    file.close()

    print("\nData appended successfully.")

except FileNotFoundError:
    print("File not found error.")

except Exception as e:
    print("Error:", e)

import csv

try:
 
    with open("students.csv", "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["ID", "Name", "Marks"])
        writer.writerow([1, "Rishika", 85])
        writer.writerow([2, "Arha", 90])
        writer.writerow([3, "Karthik", 78])

    print("\nCSV file written successfully.")
    with open("students.csv", "r") as csvfile:
        reader = csv.reader(csvfile)
        print("\nCSV File Contents:")
        for row in reader:
            print(row)

except Exception as e:
    print("CSV Error:", e)
