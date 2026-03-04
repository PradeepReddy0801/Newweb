"""
Add more products with real data and placeholder images
"""
import os
import django
import sys

sys.path.append(r'd:\APP\harvester-shop\backend')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'harvester_shop.settings')
django.setup()

from shop.models import Category, Product

# Ensure categories exist
parts_cat, _ = Category.objects.get_or_create(name='Parts & Accessories', defaults={'description': 'Parts & Accessories products'})
oils_cat, _ = Category.objects.get_or_create(name='Engine Oils & Fluids', defaults={'description': 'Engine oils, hydraulic fluids, coolants'})
harvesters_cat, _ = Category.objects.get_or_create(name='Harvesters', defaults={'description': 'Harvester machines'})
tractors_cat, _ = Category.objects.get_or_create(name='Tractors', defaults={'description': 'Tractor machines'})

# Placeholder image URLs (using placeholder service)
def get_placeholder_image(type_name):
    """Return a stable placeholder image URL"""
    return f'data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="400" height="300"><defs><linearGradient id="g"><stop offset="0%" stop-color="%234a90e2"/><stop offset="100%" stop-color="%237b68ee"/></linearGradient></defs><rect width="100%" height="100%" fill="url(%23g)"/><text x="50%" y="50%" dominant-baseline="middle" text-anchor="middle" fill="white" font-size="24" font-weight="bold">{type_name}</text></svg>'

products_data = [
    # Engine Oils & Fluids
    ('MOBIL SUPER 5W-40', oils_cat, 45.00, 'Mobil', 'Premium synthetic engine oil 5W-40', 'MOBIL-5W40-1L', 20),
    ('SHELL RIMULA R6 15W-40', oils_cat, 52.00, 'Shell', 'Heavy-duty diesel engine oil 15W-40', 'SHELL-15W40-1L', 15),
    ('CASTROL HYSPIN AWS 46', oils_cat, 38.00, 'Castrol', 'Hydraulic oil for agricultural machinery', 'CASTROL-HYD-46', 25),
    ('TOTAL DYNATRAC MG 80W-90', oils_cat, 48.00, 'Total', 'Gear oil for farm tractors', 'TOTAL-80W90-1L', 18),
    
    # Tractor Parts
    ('SPARK PLUG NGK BPR6ES', parts_cat, 15.00, 'NGK', 'Standard spark plug for small engines', 'NGK-BPR6ES', 50),
    ('AIR FILTER KA-25', parts_cat, 22.50, 'Generic', 'Engine air filter cartridge', 'AIR-FILTER-25', 30),
    ('OIL FILTER HF-303', parts_cat, 18.00, 'Generic', 'Hydraulic oil filter for tractors', 'OIL-FILTER-303', 25),
    ('FUEL FILTER FF-105', parts_cat, 20.00, 'Generic', 'Diesel fuel filter cartridge', 'FUEL-FILTER-105', 20),
    
    # Belts & Hoses
    ('V-BELT A40 (5L/6L)', parts_cat, 55.00, 'Gates', 'Agricultural machinery V-belt', 'V-BELT-A40', 12),
    ('RADIATOR HOSE KIT', parts_cat, 120.00, 'EPDM', 'Complete radiator hose set for tractor', 'RAD-HOSE-KIT', 8),
    ('HYDRAULIC HOSE 3/4" x 2M', parts_cat, 65.00, 'Generic', 'High-pressure hydraulic hose', 'HYD-HOSE-3-4', 10),
    
    # Fasteners
    ('BOLT SET 10-50MM', parts_cat, 35.00, 'Generic', 'Assorted stainless steel bolt set', 'BOLT-SET-ASSORT', 15),
    ('NUT ASSORTMENT M6-M16', parts_cat, 28.00, 'Generic', 'Medium-duty nuts assortment', 'NUT-ASSORT-M6-16', 20),
    
    # Harvester Parts
    ('REEL BLADE SET (12 BLADES)', harvesters_cat, 180.00, 'Generic', 'Replacement reel blades for harvester', 'REEL-BLADE-12', 5),
    ('CUTTING BAR ASSEMBLY', harvesters_cat, 450.00, 'Generic', 'Complete cutting bar for combine harvester', 'CUT-BAR-COMP', 3),
    ('FEEDERHOUSE GEAR', harvesters_cat, 95.00, 'Generic', 'Feederhouse drive gear', 'FEED-GEAR', 6),
    
    # Tractors
    ('TRACTOR TIRE 18.4-34', tractors_cat, 850.00, 'BKT', 'Agricultural tractor tire', 'TIRE-18.4-34', 2),
    ('SEAT ASSEMBLY COMFORT', tractors_cat, 320.00, 'Generic', 'Comfortable tractor operator seat', 'SEAT-COMFORT', 4),
    
    # Transmission & Drivetrain
    ('CLUTCH PLATE KIT', parts_cat, 280.00, 'Generic', 'Complete clutch plate assembly', 'CLUTCH-PLATE-KIT', 5),
    ('TRANSMISSION OIL 1000L', oils_cat, 2800.00, 'Shell', 'Industrial transmission oil drum', 'TRANS-OIL-1000L', 1),
]

created_count = 0
for product_name, category, price, brand, description, sku, stock in products_data:
    # Check if product already exists
    if Product.objects.filter(sku=sku).exists():
        print(f"⊘ {product_name} already exists")
        continue
    
    product = Product.objects.create(
        name=product_name,
        category=category,
        price=price,
        brand=brand,
        description=description,
        sku=sku,
        stock=stock,
        model_number=sku[:20],
        condition='new',
        image=get_placeholder_image(brand or 'Part')
    )
    print(f"✅ Added: {product_name} (SKU: {sku})")
    created_count += 1

print(f"\n{'='*60}")
print(f"✅ Successfully added {created_count} products!")
print(f"{'='*60}")
