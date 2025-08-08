import csv


output_filename = 'my_cereals.csv'

with open(output_filename,encoding="utf-8",newline="") as output_file:
    reader=csv.DictReader(output_file)
    for row in reader:
        print(row)

    #parsed data in the form of dictionary    


