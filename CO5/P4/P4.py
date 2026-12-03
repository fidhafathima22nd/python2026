import csv
with open('Employee.csv',newline='') as csvfile1:
    data=csv.DictReader(csvfile1)
    print("name","department")
    for i in data:
        print(i['name'],i['department'])
