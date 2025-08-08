import csv
csv_filename1='country_info.txt'
with open(csv_filename1,encoding='utf-8',newline="") as countries_name:
    sample=countries_name.read()
    country_dialect=csv.Sniffer().sniff(sample)
    countries_name.seek(0)
    #Line 5 creates a new sniffer object and calles its sniff method.We 
    #pass our sample as argument.
    country_reader=csv.reader(countries_name,dialect=country_dialect)
    #the sniffer worked out that the fields are delimited witha pipi charector
    #the reader used the dialect that snifft created to parse the data
    for row in country_reader:
        print(row)

#to avoid reading whole data

csv_filename1='country_info.txt'
with open(csv_filename1,encoding='utf-8',newline="") as countries_name:
    sample=""
    for line in range(3):
        sample+=countries_name.readline()
    
    country_dialect=csv.Sniffer().sniff(sample)
    countries_name.seek(0)
    #Line 5 creates a new sniffer object and calles its sniff method.We 
    #pass our sample as argument.
    country_reader=csv.reader(countries_name,dialect=country_dialect)
    country_dialect.skipinitialspace=True
    country_dialect.doublequote=True
    #the sniffer worked out that the fields are delimited witha pipi charector
    #the reader used the dialect that snifft created to parse the data
    for row in country_reader:
        print(row)      

print("*" * 80)          


attributes=[
    'delimiter',
    'doublequote',
    'escapechar',
    'lineterminator',
    'quotechar',
    'quoting',
    'skipinitialspace'
]

for attribute in attributes:
    print(f'{attribute}:{getattr(country_dialect,attribute)}')

