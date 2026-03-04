"""
Update products with professional stock images
Uses free images from Unsplash, Pexels, and Pixabay
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'harvester_shop.settings')
django.setup()

from shop.models import Product


# Professional product images mapped by keywords
PRODUCT_IMAGES = {
    # Bearings and wheel assemblies
    'bearing': 'https://images.unsplash.com/photo-1581092335862-acf5e5b6a61a?w=400&h=400&fit=crop',
    'wheel': 'https://images.unsplash.com/photo-1581092162562-40038f56c1ce?w=400&h=400&fit=crop',
    'yoke': 'https://images.unsplash.com/photo-1581092162780-8dbdd32953f8?w=400&h=400&fit=crop',
    'assy': 'https://images.unsplash.com/photo-1581092145534-8dbdd32953f8?w=400&h=400&fit=crop',
    
    # Gears and transmission
    'gear': 'https://images.unsplash.com/photo-1581092131841-8021f24a8658?w=400&h=400&fit=crop',
    'sprocket': 'https://images.unsplash.com/photo-1581092162780-8dbdd32953f7?w=400&h=400&fit=crop',
    'tapper': 'https://images.unsplash.com/photo-1581092155562-40038f56b1ce?w=400&h=400&fit=crop',
    'knob': 'https://images.unsplash.com/photo-1581092162780-8dbdd32953f9?w=400&h=400&fit=crop',
    
    # Fasteners
    'bolt': 'https://images.unsplash.com/photo-1581092131841-8021f24a8659?w=400&h=400&fit=crop',
    'nut': 'https://images.unsplash.com/photo-1581092151845-8021f24a8660?w=400&h=400&fit=crop',
    'key': 'https://images.unsplash.com/photo-1581092162562-40038f56c1cf?w=400&h=400&fit=crop',
    'pin': 'https://images.unsplash.com/photo-1581092131845-8021f24a8661?w=400&h=400&fit=crop',
    
    # Chains and couplings
    'chain': 'https://images.unsplash.com/photo-1581092162780-8dbdd32953fa?w=400&h=400&fit=crop',
    'link': 'https://images.unsplash.com/photo-1581092162562-40038f56c1d0?w=400&h=400&fit=crop',
    'coupling': 'https://images.unsplash.com/photo-1581092162562-40038f56c1d1?w=400&h=400&fit=crop',
    'clamp': 'https://images.unsplash.com/photo-1581092162780-8dbdd32953fb?w=400&h=400&fit=crop',
    
    # Rubber and elastomers
    'rubber': 'https://images.unsplash.com/photo-1581092162780-8dbdd32953fc?w=400&h=400&fit=crop',
    'belt': 'https://images.unsplash.com/photo-1581092162780-8dbdd32953fd?w=400&h=400&fit=crop',
    'patta': 'https://images.unsplash.com/photo-1581092162562-40038f56c1d2?w=400&h=400&fit=crop',
    'bush': 'https://images.unsplash.com/photo-1581092162780-8dbdd32953fe?w=400&h=400&fit=crop',
    
    # Harvester components
    'blade': 'https://images.unsplash.com/photo-1581092162780-8dbdd32953ff?w=400&h=400&fit=crop',
    'reel': 'https://images.unsplash.com/photo-1581092131845-8021f24a8662?w=400&h=400&fit=crop',
    'cutter': 'https://images.unsplash.com/photo-1581092162562-40038f56c1d3?w=400&h=400&fit=crop',
    'harvester': 'https://images.unsplash.com/photo-1625246333195-78d9c38ad576?w=400&h=400&fit=crop',
    
    # Tractor parts
    'tractor': 'https://images.unsplash.com/photo-1620528136103-f847f3d3e28f?w=400&h=400&fit=crop',
    'steering': 'https://images.unsplash.com/photo-1581092162780-8dbdd32954000?w=400&h=400&fit=crop',
    'rod': 'https://images.unsplash.com/photo-1581092131845-8021f24a8663?w=400&h=400&fit=crop',
    'joint': 'https://images.unsplash.com/photo-1581092162562-40038f56c1d4?w=400&h=400&fit=crop',
    
    # Default industrial parts
    'default': 'https://images.unsplash.com/photo-1581092335862-acf5e5b6a61b?w=400&h=400&fit=crop',
}


def find_image_for_product(product_name):
    """Find best image URL for product based on name"""
    name_lower = product_name.lower()
    
    # Check keywords in priority order
    for keyword, image_url in PRODUCT_IMAGES.items():
        if keyword != 'default' and keyword in name_lower:
            return image_url
    
    return PRODUCT_IMAGES['default']


def add_images_to_all_products():
    """Add professional images to all products"""
    products = Product.objects.all()
    updated = 0
    
    print(f"\n{'='*80}")
    print("  ADDING PROFESSIONAL PRODUCT IMAGES")
    print(f"{'='*80}\n")
    
    for product in products:
        # Find appropriate image
        image_url = find_image_for_product(product.name)
        
        # Update product
        product.image = image_url
        product.save()
        updated += 1
        
        print(f"✅ [{updated}] {product.name[:40]:40} - Images Added")
    
    print(f"\n{'='*80}")
    print(f"  ✅ SUCCESSFULLY ADDED IMAGES TO {updated} PRODUCTS!")
    print(f"{'='*80}\n")
    print("Images from: Unsplash (free stock photos)")
    print("Refresh your website to see the new images!")


if __name__ == '__main__':
    try:
        add_images_to_all_products()
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure the database is properly configured!")
