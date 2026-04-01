from models.product import Product
import json
import os
from datetime import datetime
class Inventory:
    def __init__(self, business_name="default"):
        self.business_name = business_name
        self.products = {}
        # self.sales_history will store tuples of (product_name, quantity_sold, sale_price, timestamp)
        self.sales_history = []
    
    # Add a new product to the inventory
    def add_product(self,name, price, quantity):
        # Validate input
        if price < 0 or quantity < 0:
            print("Price and quantity must be non-negative.")
            return  
        
        
        if name in self.products:
           self.products[name].quantity += quantity
           print(f"Product '{name}' already exists. Updated quantity to {self.products[name].quantity}.")
        else:
           new_product = Product(name, price, quantity)
           self.products[name] = new_product
           print(f"Product '{name}' added to inventory.")
           
           
           
    # Remove a product from the inventory by name
    def remove_product(self, name ):  
        if name in self.products:
            del self.products[name]
            print(f"Product '{name}' removed from inventory.")
        else:
            print(f"Product '{name}' not found in inventory.")    
    
    
    
            
    def update_product(self, name,quantity):
        if quantity < 0:
            print("Quantity must be non-negative.")
            return
        if name in self.products:
            self.products[name].quantity = quantity           
     
     
        
    # Search for a product by name
    def search_product(self, name):
   
       return self.products.get(name, None)
   
   
   
   
    # Display the current inventory
    def display_inventory(self):
        if not self.products:
            print("Inventory is empty.")
            return
        print("-" * 30  )
        print("Current Inventory:")
        for product in self.products.values():
            print(product)         
        print("-" * 30  )
        
    
    
        
    def get_low_stock(self, threshold=5):
        low_stock_products = [prod for prod in self.products.values() if prod.quantity < threshold]
        return low_stock_products
        
    
    
    
    def save_json(self ):
        
        folder = "data"
        if not os.path.exists(folder):
            os.makedirs(folder)
        file_name =f"{self.business_name}_inventory.json"
        file_path = os.path.join(folder, file_name)
        data_to_save = {name:prod.__dict__ for name, prod in self.products.items()}
        with open(file_path, 'w',encoding='utf-8') as f:
            json.dump(data_to_save, f, indent=4, ensure_ascii=False)
        
        print(f"Inventory saved to {file_path} successfully.")
    
    
    
    
    
    def load_json(self):
        file_name = f"{self.business_name}_inventory.json"
        file_path = os.path.join("data", file_name)
        if not os.path.exists(file_path):
            print(f"File '{file_path}' not found. Starting with an empty inventory.")
            return
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data_loaded = json.load(f)
            
                self.products = {name: Product(**prod) for name, prod in data_loaded.items()}
                print(f"Inventory loaded from {file_path} successfully.")
        except FileNotFoundError:
                        print(f"File '{file_path}' not found. Starting with an empty inventory.")
        except json.JSONDecodeError:
            print(f"Error decoding JSON from '{file_path}'. Starting with an empty inventory.")   
    
    
    
    
    
    
    def record_sale(self, product_name, quantity_sold):
        product = self.search_product(product_name)
        if not product:
            print(f"Product '{product_name}' not found in inventory.")
            return
        if quantity_sold > product.quantity:
            print(f"Not enough stock for '{product_name}'. Available: {product.quantity}, Requested: {quantity_sold}.")
            return
        
        if product and product.quantity >= quantity_sold:
            product.quantity -= quantity_sold
        
            sale_record = {
                "name": product.name,
                "quantity": quantity_sold,
                "price": product.price,
                "total_sale": product.price * quantity_sold,
                "timestamp": datetime.now().isoformat()
            }
            self.sales_history.append(sale_record)
            print(f" {quantity_sold} units of '{product_name}' ")
            return True
        else:
            print(f"Not enough stock for '{product_name}'. Available: {product.quantity}, Requested: {quantity_sold}.")
            return False
     
     
     
        
    def display_sales_history(self):
        if not self.sales_history:
            print("No sales recorded.")
            return
        print("-" * 30)
        print("Sales History:")
        for sale in self.sales_history:
            print(f"{sale['timestamp']}: Sold {sale['quantity']} units of '{sale['name']}' at ${sale['price']} each (Total: ${sale['total_sale']})")
            print("-" * 30) 
    
    
    
    
            
    def save_sales_history(self):
            file_name = f"{self.business_name}_sales_history.json"
            folder = "data"
            if not os.path.exists(folder):
                os.makedirs(folder)
            file_path = os.path.join(folder, file_name)
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(self.sales_history, f, indent=4, ensure_ascii=False)
            print(f"Sales history saved to {file_path} successfully.")  
   
   
   
   
    def load_sales_history(self):
        file_name = f"{self.business_name}_sales_history.json"
        file_path = os.path.join("data", file_name)
        if not os.path.exists(file_path):
            print(f"File '{file_path}' not found. Starting with an empty sales history.")
            return
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                    self.sales_history = json.load(f)
            print(f"Sales history loaded from {file_path} successfully.")
        except FileNotFoundError:
                print(f"File '{file_path}' not found. Starting with an empty sales history.")
        except json.JSONDecodeError:
                print(f"Error decoding JSON from '{file_path}'. Starting with an empty sales history.")         
     
     
     
    def generate_report(self):
         # This method can be implemented to generate various reports based on inventory and sales data
        print("\n ----------------------- דוח מכירות והכנסות -----------------------   ")
        if not self.sales_history:
             print("No sales recorded. No report to generate. אין מכירות רשומות. אין דוח לייצר.")           
             return
        total_revenue = 0
        for sale in self.sales_history:
            print(f"{sale['timestamp']}: Sold {sale['quantity']} units of '{sale['name']}' at ${sale['price']} each (Total: ${sale['total_sale']})") 
            total_revenue += sale['total_sale']
        print(f"\nTotal Revenue: ${total_revenue}")
        print("-" * 30)
        