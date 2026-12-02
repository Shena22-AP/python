import csv
data={"Name":"anu","age":21}
with open("data1.csv","w",newline="")as file:
  writer=csv.writer(file)
  for key,value in data.items():
     writer.writerow([key,value])

with open("data1.csv","r") as file:
     reader=csv.reader(file)
     for row in reader:
        print(row)  