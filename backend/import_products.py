"""
Script to import products from CSV file or JSON
Place your product data in: products.csv or products.json
"""

import os
import django
import csv
import json
from pathlib import Path

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'harvester_shop.settings')
django.setup()

from shop.models import Product, Category


def import_from_csv(csv_file='products.csv'):
    """Import products from CSV file"""
    if not Path(csv_file).exists():
        print(f"❌ {csv_file} not found!")
        print("Format should be: name, description, price, brand, model_number, category, stock, condition, image_url")
        return

    try:
        with open(csv_file, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            count = 0
            
            for row in reader:
                try:
                    # Get or create category
                    category_name = row.get('category', 'Other')
                    category, _ = Category.objects.get_or_create(
                        name=category_name,
                        defaults={'description': f'{category_name} products'}
                    )

                    # Create product
                    product = Product.objects.create(
                        name=row['name'],
                        description=row.get('description', ''),
                        price=float(row['price']),
                        brand=row.get('brand', 'Unknown'),
                        model_number=row.get('model_number', ''),
                        condition=row.get('condition', 'new'),
                        stock=int(row.get('stock', 0)),
                        sku=row.get('sku', f"SKU-{count}"),
                        category=category,
                        image=row.get('image_url', ''),
                    )
                    count += 1
                    print(f"✅ Added: {product.name}")
                    
                except Exception as e:
                    print(f"⚠️ Error adding {row.get('name', 'Unknown')}: {e}")

        print(f"\n✅ Successfully imported {count} products!")

    except Exception as e:
        print(f"❌ Error reading CSV: {e}")


def import_from_json(json_file='products.json'):
    """Import products from JSON file"""
    if not Path(json_file).exists():
        print(f"❌ {json_file} not found!")
        return

    try:
        with open(json_file, 'r', encoding='utf-8') as file:
            data = json.load(file)
            products = data if isinstance(data, list) else data.get('products', [])
            count = 0

            for item in products:
                try:
                    category, _ = Category.objects.get_or_create(
                        name=item.get('category', 'Other'),
                        defaults={'description': 'Product category'}
                    )

                    product = Product.objects.create(
                        name=item['name'],
                        description=item.get('description', ''),
                        price=float(item['price']),
                        brand=item.get('brand', 'Unknown'),
                        model_number=item.get('model_number', ''),
                        condition=item.get('condition', 'new'),
                        stock=int(item.get('stock', 0)),
                        sku=item.get('sku', f"SKU-{count}"),
                        category=category,
                        image=item.get('image_url', ''),
                    )
                    count += 1
                    print(f"✅ Added: {product.name}")

                except Exception as e:
                    print(f"⚠️ Error: {e}")

        print(f"\n✅ Successfully imported {count} products!")

    except Exception as e:
        print(f"❌ Error reading JSON: {e}")


def create_sample_data():
    """Create sample products for testing"""
    print("Creating sample data...")

    categories_data = [
        {'name': 'Harvesters', 'description': 'Combine harvesters and specialized harvesting equipment'},
        {'name': 'Tractors', 'description': 'Agricultural tractors for farming'},
        {'name': 'Parts & Accessories', 'description': 'Replacement parts and accessories'},
    ]

    products_data = [
        {
            'name': 'CLAAS Combine Harvester LEXION 770',
            'description': 'Professional combine harvester for large-scale farming. High capacity grain tank.',
            'price': 85000,
            'brand': 'CLAAS',
            'model_number': 'LEXION 770',
            'category': 'Harvesters',
            'condition': 'new',
            'stock': 5,
            'sku': 'CLAAS-770-001',
        },
        {
            'name': 'John Deere Tractor 7R 330',
            'description': 'Powerful agricultural tractor suitable for small to medium farms.',
            'price': 45000,
            'brand': 'John Deere',
            'model_number': '7R 330',
            'category': 'Tractors',
            'condition': 'used',
            'stock': 3,
            'sku': 'JD-7R330-001',
        },
        {
            'name': 'AGCO Massey Ferguson Tractor 4708',
            'description': 'Compact tractor with good fuel efficiency and versatile attachments.',
            'price': 32000,
            'brand': 'AGCO',
            'model_number': 'MF 4708',
            'category': 'Tractors',
            'condition': 'used',
            'stock': 2,
            'sku': 'AGCO-MF4708-001',
        },
        {
            'name': 'Combine Harvester Blade Kit',
            'description': 'Replacement blade set for CLAAS harvesters. Includes 24 blades.',
            'price': 1200,
            'brand': 'CLAAS',
            'model_number': 'BLADE-KIT-001',
            'category': 'Parts & Accessories',
            'condition': 'new',
            'stock': 15,
            'sku': 'CLAAS-BLADE-001',
        },
        {
            'name': 'Tractor Hydraulic Hose Set',
            'description': 'Complete hydraulic hose replacement set for tractors. Multiple sizes.',
            'price': 450,
            'brand': 'Universal',
            'model_number': 'HYD-HOSE-UNIVERSAL',
            'category': 'Parts & Accessories',
            'condition': 'new',
            'stock': 25,
            'sku': 'HYDR-HOSE-001',
        },
    ]

    # Create categories
    for cat_data in categories_data:
        cat, created = Category.objects.get_or_create(
            name=cat_data['name'],
            defaults={'description': cat_data['description']}
        )
        if created:
            print(f"✅ Created category: {cat.name}")

    # Create products
    for prod_data in products_data:
        category = Category.objects.get(name=prod_data['category'])
        prod, created = Product.objects.get_or_create(
            sku=prod_data['sku'],
            defaults={
                'name': prod_data['name'],
                'description': prod_data['description'],
                'price': prod_data['price'],
                'brand': prod_data['brand'],
                'model_number': prod_data['model_number'],
                'condition': prod_data['condition'],
                'stock': prod_data['stock'],
                'category': category,
            }
        )
        if created:
            print(f"✅ Created product: {prod.name}")
        else:
            print(f"⚠️ Product already exists: {prod.name}")

    print("\n✅ Sample data created successfully!")


if __name__ == '__main__':
    import sys

    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == 'csv':
            csv_file = sys.argv[2] if len(sys.argv) > 2 else 'products.csv'
            import_from_csv(csv_file)
        elif command == 'json':
            json_file = sys.argv[2] if len(sys.argv) > 2 else 'products.json'
            import_from_json(json_file)
        elif command == 'sample':
            create_sample_data()
        else:
            print("Usage:")
            print("  python import_products.py sample              # Create sample data")
            print("  python import_products.py csv [file.csv]     # Import from CSV")
            print("  python import_products.py json [file.json]   # Import from JSON")
    else:
        print("Creating sample data by default...")
        create_sample_data()
