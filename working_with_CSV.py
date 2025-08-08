#CSV-comma separated values
#Many database systems can can export their data as csv
#A csv file contains no of rows with each row having same no of columns
#each field is separated by some value(tabs,spaces,comma,pipe)

import csv

csv_filename="OlympicMedals_2020.csv"

with open(csv_filename,encoding='utf-8',newline="") as csv_file:
    reader=csv.reader(csv_file)
    headers=csv_file.readline().strip('\n').split(",")
    print(f'column headers:{headers}')
    for row in reader:
        print(row)


csv_filename1='country_info.txt'
with open(csv_filename1,encoding='utf-8',newline="") as countries_name:
    country_reader=csv.reader(countries_name,delimiter="|")
    for row in country_reader:
        print(row)