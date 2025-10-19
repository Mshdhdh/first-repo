import csv

with open('Bestseller - Sheet1.csv','r',encoding='utf8') as file:
    file.readline()  # skip the header row
    
    csv_reader = csv.reader(file)

    max_sales = 0
    best_selling_book = None

    for row in csv_reader:
        current_sales = float(row[4])  # convert sales column to number
        if current_sales > max_sales:
            max_sales = current_sales
            best_selling_book = row

print("Best selling book:", best_selling_book[0], "with sales:", max_sales)
