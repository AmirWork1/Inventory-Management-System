from logic import inventory
 
BUSINESS_NAME = "Music_Store"
def main_menu():
    inv = inventory.Inventory(BUSINESS_NAME)
    inv.load_json()
    inv.load_sales_history()
    while True:
        print("\n -----------------------מערכת ניהול מלאי-----------------------")
        print("1. הוספת מוצר")
        print("2. הסרת מוצר")   
        print("3. עדכון כמות מוצר")
        print("4. חיפוש מוצר")
        print("5. הצגת המלאי")  
        print("6. הצגת היסטוריית מכירות")
        print("7. למכירה של מוצר")
        print("8. יצירת דוח מכירות")
        print("0. שמירת המלאי ויציאה ")
        low_stock_products = inv.get_low_stock()
        print(f"מוצרים עם כמות נמוכה: {len(low_stock_products)}")
        print("מוצרים עם כמות נמוכה:")
        
        for product in low_stock_products:
            print(f"  - {product.name}: {product.quantity}")
        choice = input("בחר אפשרות (1-6): ")
        if choice == '1':
            name = input("הכנס שם מוצר: ")
            price = float(input("הכנס מחיר מוצר: "))
            quantity = int(input("הכנס כמות מוצר: "))
            inv.add_product(name, price, quantity)
            inv.save_json()  # שמירת המלאי לאחר הוספת מוצר
        elif choice == '2':
            name = input("הכנס שם מוצר להסרה: ")
            inv.remove_product(name)
            inv.save_json()  # שמירת המלאי לאחר הסרת מוצר
        elif choice == '3':
            name = input("הכנס שם מוצר לעדכון כמות: ")
            quantity = int(input("הכנס כמות חדשה: "))
            inv.update_product(name, quantity)
            inv.save_json()  # שמירת המלאי לאחר עדכון כמות
        elif choice == '4':
            name = input("הכנס שם מוצר לחיפוש: ")
            product = inv.search_product(name)
            if product:
                print(product)
            else:
                print(f"לא נמצא מוצר בשם '{name}'.")
        elif choice == '5':
            inv.display_inventory()
        elif choice == '6':
            inv.display_sales_history()
        elif choice == '7':
            name = input("הכנס שם מוצר למכירה: ")
            quantity = int(input("הכנס כמות למכירה: "))
            inv.record_sale(name, quantity)
        
        elif choice == '8':
            inv.generate_report()

        elif choice == '0':
            inv.save_json()
            inv.save_sales_history()
            print("המלאי ונתח מכירות נשמרו. יציאה מהמערכת.")
            break
        else:
            print("בחירה לא חוקית. נסה שוב.")
