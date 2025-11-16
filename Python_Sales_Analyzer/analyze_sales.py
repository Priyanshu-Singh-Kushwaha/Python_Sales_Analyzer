import csv

def analyze_sales(csv_file):
    total_revenue = 0
    total_items = 0
    rows = 0

    with open(csv_file, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            qty = int(row['quantity'])
            price = float(row['price_per_unit'])
            total_items += qty
            total_revenue += qty * price
            rows += 1

    avg_order_value = total_revenue / rows if rows else 0

    print("Total Revenue:", total_revenue)
    print("Total Items Sold:", total_items)
    print("Average Order Value:", avg_order_value)

if __name__ == "__main__":
    analyze_sales("sales_data.csv")
