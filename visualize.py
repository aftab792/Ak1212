import matplotlib.pyplot as plt
import numpy as np

def generate_sales_data_chart():
    """Generates and saves a bar chart of sample sales data."""
    # Sample data
    products = ['Product A', 'Product B', 'Product C', 'Product D', 'Product E']
    sales = [23, 45, 55, 30, 15]

    # Create a bar chart
    plt.figure(figsize=(10, 6))
    plt.bar(products, sales, color='skyblue')

    # Add titles and labels
    plt.title('Sample Sales Data')
    plt.xlabel('Products')
    plt.ylabel('Sales (in units)')

    # Save the chart to a file
    output_filename = 'sales_chart.png'
    plt.savefig(output_filename)
    print(f"Chart saved as '{output_filename}'")

def main():
    """Main function to generate the visualization."""
    print("Generating a bar chart from sample sales data...")
    generate_sales_data_chart()
    print("Done.")

if __name__ == "__main__":
    main()
