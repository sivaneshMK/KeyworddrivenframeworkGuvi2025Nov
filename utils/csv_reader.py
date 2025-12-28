import csv


def read_test_steps(file_path, test_name):
    steps =[]
    with open(file_path, newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row['test_name'] == test_name:
                steps.append(row)
    return steps

