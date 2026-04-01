# Inventory Management System

A comprehensive Python-based inventory management system for businesses. This system allows you to track products, manage stock levels, record sales, and generate reports.

## Features

- **Product Management**
  - Add new products to inventory
  - Remove products from inventory
  - Update product quantities
  - Search for products by name

- **Inventory Tracking**
  - Display all products in inventory
  - Monitor low stock products (configurable threshold)
  - Track product prices and quantities

- **Sales Management**
  - Record product sales with timestamps
  - Prevent overselling (validate stock availability)
  - Maintain sales history with transaction details

- **Reporting**
  - Display complete sales history
  - Generate sales and revenue reports
  - Calculate total revenue from sales

- **Data Persistence**
  - Save inventory to JSON files
  - Load inventory from stored data
  - Maintain sales history records

## Project Structure

```
.
├── main.py                          # Entry point for the application
├── data/                            # Data storage directory
│   ├── inventory_data.json          # Sample inventory data
│   ├── Music_Store_inventory.json   # Business inventory file
│   └── Music_Store_sales_history.json # Business sales records
├── logic/
│   ├── __init__.py
│   ├── inventory.py                 # Core inventory logic and operations
│   └── main_menu.py                 # Command-line menu interface
├── models/
│   ├── product.py                   # Product class definition
│   └── save_load_json.py            # JSON file handling utilities
└── GUI/                             # GUI implementation (optional)
```

## Installation

### Requirements
- Python 3.7 or higher
- No external dependencies required (uses only standard library)

### Setup

1. Clone or download the project
2. Navigate to the project directory:
   ```bash
   cd "Inventory Management System"
   ```

3. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

## Usage

### Running the Application

Start the application from the command line:

```bash
python main.py
```

### Command-Line Menu Options

The application provides the following options:

1. **Add Product** - Add a new product to inventory
2. **Remove Product** - Delete a product from inventory
3. **Update Product Quantity** - Modify the quantity of an existing product
4. **Search Product** - Find a product by name
5. **Display Inventory** - View all products currently in stock
6. **Display Sales History** - View all recorded sales transactions
7. **Record Sale** - Process a product sale
8. **Generate Report** - Create a sales and revenue report
9. **Save and Exit** - Save all changes and close the application

### Low Stock Alert

The system automatically monitors products with low stock levels and displays them in the menu. Default threshold is 5 units (configurable).

## Data Models

### Product
```python
class Product:
    - name (str): Product name
    - price (float): Product price per unit
    - quantity (int): Current quantity in stock
```

### Sale Record
```python
{
    "name": str,           # Product name
    "quantity": int,       # Quantity sold
    "price": float,        # Price per unit
    "total_sale": float,   # Total sale amount
    "timestamp": str       # ISO format timestamp
}
```

## File Format

### Inventory JSON (Music_Store_inventory.json)
```json
{
    "Product Name": {
        "name": "Product Name",
        "price": 29.99,
        "quantity": 50
    }
}
```

### Sales History JSON (Music_Store_sales_history.json)
```json
[
    {
        "name": "Product Name",
        "quantity": 5,
        "price": 29.99,
        "total_sale": 149.95,
        "timestamp": "2026-04-01T12:30:45.123456"
    }
]
```

## Configuration

The business name is configured in `logic/main_menu.py`:

```python
BUSINESS_NAME = "Music_Store"  # Change this to your business name
```

This name is used for saving and loading inventory and sales history files.

## Core Methods

### Inventory Class (`logic/inventory.py`)

- `add_product(name, price, quantity)` - Add a product to inventory
- `remove_product(name)` - Remove a product from inventory
- `update_product(name, quantity)` - Update product quantity
- `search_product(name)` - Search for a product
- `display_inventory()` - Display all products
- `get_low_stock(threshold=5)` - Get products below threshold
- `record_sale(product_name, quantity_sold)` - Process a sale
- `display_sales_history()` - Show all sales records
- `generate_report()` - Generate sales report
- `save_json()` - Save inventory to JSON file
- `load_json()` - Load inventory from JSON file
- `save_sales_history()` - Save sales history to JSON
- `load_sales_history()` - Load sales history from JSON

## Error Handling

The system includes validation for:
- Negative prices or quantities
- Overselling (insufficient stock)
- Missing files (starts with empty inventory)
- Invalid JSON format (falls back to empty data)

## Language

The command-line interface is primarily in Hebrew, with English comments in the code.

## Future Enhancements

- Product categories
- Stock expiration dates
- Discount management
- Customer information tracking
- Advanced analytics and forecasting
- Multi-business support
- Database integration (instead of JSON)

## License

This project is provided as-is for inventory management purposes.
