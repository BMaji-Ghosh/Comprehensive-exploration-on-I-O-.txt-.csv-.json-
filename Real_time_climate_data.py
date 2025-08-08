#https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/global/time-series

import json
json_data_source="Temperature_anomaly.json"
with open(json_data_source,"r",encoding='utf-8') as data:
    anomalies=json.load(data)

print(anomalies)

print(anomalies['description'])

for year,value in anomalies['data'].items():
    year,value["anomaly"]=int(year),float(value["anomaly"])
    print(f"{year}...{value['anomaly']:6.2f}")
