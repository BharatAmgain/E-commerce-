from django.core.management.base import BaseCommand
from products.models import Category, Brand, Product, ProductSize


class Command(BaseCommand):
    help = 'Create sample products for the application'

    def handle(self, *args, **options):
        # Create categories
        categories_data = [
            {'name': "Running Shoes", 'slug': "running-shoes"},
            {'name': "Basketball Shoes", 'slug': "basketball-shoes"},
            {'name': "Casual Sneakers", 'slug': "casual-sneakers"},
            {'name': "Formal Shoes", 'slug': "formal-shoes"},
            {'name': "Sandals & Slides", 'slug': "sandals-slides"},
            {'name': "Boots", 'slug': "boots"},
            {'name': "Training Shoes", 'slug': "training-shoes"},
            {'name': "Hiking Shoes", 'slug': "hiking-shoes"},
            {'name': "Skate Shoes", 'slug': "skate-shoes"},
            {'name': "Soccer Cleats", 'slug': "soccer-cleats"},
        ]

        categories = {}
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults=cat_data
            )
            categories[cat_data['slug']] = category

        # Create brands
        brands_data = [
            {'name': "Nike", 'slug': "nike"},
            {'name': "Adidas", 'slug': "adidas"},
            {'name': "Puma", 'slug': "puma"},
            {'name': "New Balance", 'slug': "new-balance"},
            {'name': "Converse", 'slug': "converse"},
            {'name': "Vans", 'slug': "vans"},
            {'name': "Reebok", 'slug': "reebok"},
            {'name': "Under Armour", 'slug': "under-armour"},
            {'name': "Skechers", 'slug': "skechers"},
            {'name': "ASICS", 'slug': "asics"},
            {'name': "Jordan", 'slug': "jordan"},
            {'name': "Timberland", 'slug': "timberland"},
            {'name': "Dr. Martens", 'slug': "dr-martens"},
            {'name': "Clarks", 'slug': "clarks"},
            {'name': "Salomon", 'slug': "salomon"},
            {'name': "Birkenstock", 'slug': "birkenstock"},
            {'name': "Crocs", 'slug': "crocs"},
            {'name': "Steve Madden", 'slug': "steve-madden"},
        ]

        brands = {}
        for brand_data in brands_data:
            brand, created = Brand.objects.get_or_create(
                slug=brand_data['slug'],
                defaults=brand_data
            )
            brands[brand_data['slug']] = brand

        # Create sample products with various types
        products_data = [
            # Nike Products
            {
                'name': 'Nike Air Max 270',
                'slug': 'nike-air-max-270',
                'description': 'The Nike Air Max 270 delivers comfortable all-day wear with revolutionary Air technology and modern styling.',
                'price': 150.00,
                'discount_price': 129.99,
                'category': categories['running-shoes'],
                'brand': brands['nike'],
                'gender': 'M',
                'featured': True,
                'image_id': '1606107557195-0e29a4b5b4aa'
            },
            {
                'name': 'Nike Air Force 1',
                'slug': 'nike-air-force-1',
                'description': 'The classic basketball shoe that revolutionized the game and became a streetwear icon.',
                'price': 100.00,
                'category': categories['casual-sneakers'],
                'brand': brands['nike'],
                'gender': 'U',
                'featured': True,
                'image_id': '1542292566-6c4b3b8c1c8a'
            },
            {
                'name': 'Nike React Infinity Run',
                'slug': 'nike-react-infinity-run',
                'description': 'Designed to help reduce injury and keep you running with smooth, responsive cushioning.',
                'price': 160.00,
                'category': categories['running-shoes'],
                'brand': brands['nike'],
                'gender': 'W',
                'image_id': '1460353581641-37baddab0fa2'
            },

            # Adidas Products
            {
                'name': 'Adidas Ultraboost 22',
                'slug': 'adidas-ultraboost-22',
                'description': 'Experience ultimate energy return with Boost technology in these premium running shoes.',
                'price': 180.00,
                'category': categories['running-shoes'],
                'brand': brands['adidas'],
                'gender': 'W',
                'featured': True,
                'image_id': '1542280756-74b2f55e73ab'
            },
            {
                'name': 'Adidas Superstar',
                'slug': 'adidas-superstar',
                'description': 'The iconic shell-toe sneaker that became a cultural phenomenon in hip-hop and sports.',
                'price': 85.00,
                'category': categories['casual-sneakers'],
                'brand': brands['adidas'],
                'gender': 'U',
                'image_id': '1600185365483-26d7a4cc7519'
            },
            {
                'name': 'Adidas NMD_R1',
                'slug': 'adidas-nmd-r1',
                'description': 'Modern, sleek design with responsive Boost cushioning for all-day comfort.',
                'price': 130.00,
                'category': categories['casual-sneakers'],
                'brand': brands['adidas'],
                'gender': 'U',
                'image_id': '1600185365483-26d7a4cc7519'
            },

            # Jordan Products
            {
                'name': 'Air Jordan 1 Retro High',
                'slug': 'air-jordan-1-retro-high',
                'description': 'The iconic Air Jordan 1 combines classic style with modern basketball performance.',
                'price': 170.00,
                'category': categories['basketball-shoes'],
                'brand': brands['jordan'],
                'gender': 'U',
                'featured': True,
                'image_id': '1606107557195-0e29a4b5b4aa'
            },
            {
                'name': 'Jordan Delta 2',
                'slug': 'jordan-delta-2',
                'description': 'Versatile design that blends comfort, durability, and style for everyday wear.',
                'price': 130.00,
                'category': categories['casual-sneakers'],
                'brand': brands['jordan'],
                'gender': 'U',
                'image_id': '1542292566-6c4b3b8c1c8a'
            },

            # Puma Products
            {
                'name': 'Puma RS-X',
                'slug': 'puma-rs-x',
                'description': 'Bold and futuristic, the RS-X brings retro running style to the streets.',
                'price': 110.00,
                'discount_price': 89.99,
                'category': categories['casual-sneakers'],
                'brand': brands['puma'],
                'gender': 'U',
                'image_id': '1600185365483-26d7a4cc7519'
            },
            {
                'name': 'Puma Cali Sport',
                'slug': 'puma-cali-sport',
                'description': 'Vintage-inspired sneakers with modern comfort and West Coast vibes.',
                'price': 80.00,
                'category': categories['casual-sneakers'],
                'brand': brands['puma'],
                'gender': 'W',
                'image_id': '1525966222134-fcfa99b8ae77'
            },

            # New Balance Products
            {
                'name': 'New Balance 574',
                'slug': 'new-balance-574',
                'description': 'Timeless silhouette with superior comfort and versatile style.',
                'price': 84.99,
                'category': categories['casual-sneakers'],
                'brand': brands['new-balance'],
                'gender': 'U',
                'image_id': '1542292566-6c4b3b8c1c8a'
            },
            {
                'name': 'New Balance Fresh Foam 1080',
                'slug': 'new-balance-fresh-foam-1080',
                'description': 'Premium running shoes with exceptional cushioning and responsive ride.',
                'price': 149.99,
                'category': categories['running-shoes'],
                'brand': brands['new-balance'],
                'gender': 'M',
                'image_id': '1460353581641-37baddab0fa2'
            },

            # Converse Products
            {
                'name': 'Converse Chuck Taylor All Star',
                'slug': 'converse-chuck-taylor',
                'description': 'The classic canvas sneaker that never goes out of style.',
                'price': 55.00,
                'category': categories['casual-sneakers'],
                'brand': brands['converse'],
                'gender': 'U',
                'image_id': '1525966222134-fcfa99b8ae77'
            },
            {
                'name': 'Converse Run Star Hike',
                'slug': 'converse-run-star-hike',
                'description': 'Platform sneaker with rugged outsole for a bold, elevated look.',
                'price': 110.00,
                'category': categories['casual-sneakers'],
                'brand': brands['converse'],
                'gender': 'W',
                'image_id': '1549298916-b41d501d3772'
            },

            # Vans Products
            {
                'name': 'Vans Old Skool',
                'slug': 'vans-old-skool',
                'description': 'The iconic skate shoe with the classic side stripe.',
                'price': 60.00,
                'category': categories['skate-shoes'],
                'brand': brands['vans'],
                'gender': 'U',
                'image_id': '1549298916-b41d501d3772'
            },
            {
                'name': 'Vans Sk8-Hi',
                'slug': 'vans-sk8-hi',
                'description': 'High-top skate shoe with reinforced support and durable construction.',
                'price': 75.00,
                'category': categories['skate-shoes'],
                'brand': brands['vans'],
                'gender': 'U',
                'image_id': '1542292566-6c4b3b8c1c8a'
            },

            # Reebok Products
            {
                'name': 'Reebok Nano X1',
                'slug': 'reebok-nano-x1',
                'description': 'Versatile training shoes for crossfit and gym workouts.',
                'price': 130.00,
                'category': categories['training-shoes'],
                'brand': brands['reebok'],
                'gender': 'U',
                'image_id': '1606107557195-0e29a4b5b4aa'
            },
            {
                'name': 'Reebok Classic Leather',
                'slug': 'reebok-classic-leather',
                'description': 'Timeless casual sneakers with premium leather construction.',
                'price': 75.00,
                'category': categories['casual-sneakers'],
                'brand': brands['reebok'],
                'gender': 'U',
                'image_id': '1600185365483-26d7a4cc7519'
            },

            # Under Armour Products
            {
                'name': 'Under Armour Curry 8',
                'slug': 'under-armour-curry-8',
                'description': 'High-performance basketball shoes with superior traction.',
                'price': 140.00,
                'category': categories['basketball-shoes'],
                'brand': brands['under-armour'],
                'gender': 'M',
                'image_id': '1542280756-74b2f55e73ab'
            },
            {
                'name': 'Under Armour HOVR Phantom',
                'slug': 'under-armour-hovr-phantom',
                'description': 'Connected running shoes with energy return cushioning.',
                'price': 150.00,
                'category': categories['running-shoes'],
                'brand': brands['under-armour'],
                'gender': 'M',
                'image_id': '1460353581641-37baddab0fa2'
            },

            # Skechers Products
            {
                'name': 'Skechers Go Walk 5',
                'slug': 'skechers-go-walk-5',
                'description': 'Lightweight walking shoes with responsive cushioning.',
                'price': 65.00,
                'category': categories['casual-sneakers'],
                'brand': brands['skechers'],
                'gender': 'W',
                'image_id': '1525966222134-fcfa99b8ae77'
            },
            {
                'name': 'Skechers D-Lites',
                'slug': 'skechers-d-lites',
                'description': 'Chunky sneakers with 90s retro style and modern comfort.',
                'price': 70.00,
                'category': categories['casual-sneakers'],
                'brand': brands['skechers'],
                'gender': 'W',
                'image_id': '1549298916-b41d501d3772'
            },

            # ASICS Products
            {
                'name': 'ASICS Gel-Kayano 28',
                'slug': 'asics-gel-kayano-28',
                'description': 'Stability running shoes with advanced support and cushioning.',
                'price': 160.00,
                'category': categories['running-shoes'],
                'brand': brands['asics'],
                'gender': 'M',
                'image_id': '1460353581641-37baddab0fa2'
            },
            {
                'name': 'ASICS Gel-Quantum 360',
                'slug': 'asics-gel-quantum-360',
                'description': 'Maximum cushioning running shoes for ultimate comfort.',
                'price': 170.00,
                'category': categories['running-shoes'],
                'brand': brands['asics'],
                'gender': 'W',
                'image_id': '1542280756-74b2f55e73ab'
            },

            # Timberland Products
            {
                'name': 'Timberland Premium Boots',
                'slug': 'timberland-premium-boots',
                'description': 'Durable and stylish waterproof boots for all weather conditions.',
                'price': 220.00,
                'discount_price': 189.99,
                'category': categories['boots'],
                'brand': brands['timberland'],
                'gender': 'M',
                'featured': True,
                'image_id': '1542292566-6c4b3b8c1c8a'
            },
            {
                'name': 'Timberland Hiking Boots',
                'slug': 'timberland-hiking-boots',
                'description': 'Rugged hiking boots with superior traction and ankle support.',
                'price': 180.00,
                'category': categories['hiking-shoes'],
                'brand': brands['timberland'],
                'gender': 'U',
                'image_id': '1542292566-6c4b3b8c1c8a'
            },

            # Dr. Martens Products
            {
                'name': 'Dr. Martens 1460 Boots',
                'slug': 'dr-martens-1460',
                'description': 'Iconic 8-eyelet boots with air-cushioned soles and durable construction.',
                'price': 150.00,
                'category': categories['boots'],
                'brand': brands['dr-martens'],
                'gender': 'U',
                'image_id': '1600185365483-26d7a4cc7519'
            },

            # Clarks Products
            {
                'name': 'Clarks Desert Boots',
                'slug': 'clarks-desert-boots',
                'description': 'Classic suede desert boots with crepe rubber soles.',
                'price': 130.00,
                'category': categories['casual-sneakers'],
                'brand': brands['clarks'],
                'gender': 'M',
                'image_id': '1525966222134-fcfa99b8ae77'
            },

            # Salomon Products
            {
                'name': 'Salomon Speedcross 5',
                'slug': 'salomon-speedcross-5',
                'description': 'Trail running shoes with aggressive grip for muddy conditions.',
                'price': 130.00,
                'category': categories['hiking-shoes'],
                'brand': brands['salomon'],
                'gender': 'M',
                'image_id': '1460353581641-37baddab0fa2'
            },

            # Birkenstock Products
            {
                'name': 'Birkenstock Arizona',
                'slug': 'birkenstock-arizona',
                'description': 'Classic two-strap sandals with contoured cork footbed.',
                'price': 100.00,
                'category': categories['sandals-slides'],
                'brand': brands['birkenstock'],
                'gender': 'U',
                'image_id': '1549298916-b41d501d3772'
            },

            # Crocs Products
            {
                'name': 'Crocs Classic Clog',
                'slug': 'crocs-classic-clog',
                'description': 'Lightweight, comfortable clogs with ventilation ports.',
                'price': 49.99,
                'category': categories['sandals-slides'],
                'brand': brands['crocs'],
                'gender': 'U',
                'image_id': '1525966222134-fcfa99b8ae77'
            },

            # Steve Madden Products
            {
                'name': 'Steve Madden Dress Shoes',
                'slug': 'steve-madden-dress-shoes',
                'description': 'Elegant leather oxfords for formal occasions and business wear.',
                'price': 120.00,
                'category': categories['formal-shoes'],
                'brand': brands['steve-madden'],
                'gender': 'M',
                'image_id': '1600185365483-26d7a4cc7519'
            },
            {
                'name': 'Steve Madden Heels',
                'slug': 'steve-madden-heels',
                'description': 'Stylish high heels for special occasions and evening wear.',
                'price': 89.99,
                'category': categories['formal-shoes'],
                'brand': brands['steve-madden'],
                'gender': 'W',
                'image_id': '1549298916-b41d501d3772'
            },

            # Soccer Cleats
            {
                'name': 'Adidas Predator Freak',
                'slug': 'adidas-predator-freak',
                'description': 'Advanced soccer cleats with enhanced control and precision.',
                'price': 250.00,
                'category': categories['soccer-cleats'],
                'brand': brands['adidas'],
                'gender': 'M',
                'image_id': '1460353581641-37baddab0fa2'
            },
            {
                'name': 'Nike Mercurial Superfly',
                'slug': 'nike-mercurial-superfly',
                'description': 'Elite soccer cleats designed for speed and agility.',
                'price': 275.00,
                'category': categories['soccer-cleats'],
                'brand': brands['nike'],
                'gender': 'M',
                'image_id': '1542280756-74b2f55e73ab'
            },
        ]

        for product_data in products_data:
            image_id = product_data.pop('image_id', '1606107557195-0e29a4b5b4aa')
            product, created = Product.objects.get_or_create(
                slug=product_data['slug'],
                defaults=product_data
            )

            if created:
                # Update the image_id for the created product
                product.image_id = image_id
                product.save()

                # Add sizes
                if product_data['category'].slug in ['soccer-cleats']:
                    sizes = ['7', '8', '9', '10', '11']
                elif product_data['gender'] == 'M':
                    sizes = ['7', '8', '9', '10', '11', '12', '13']
                elif product_data['gender'] == 'W':
                    sizes = ['5', '6', '7', '8', '9', '10']
                else:  # Unisex
                    sizes = ['7', '8', '9', '10', '11', '12']

                for size in sizes:
                    ProductSize.objects.create(product=product, size=size, quantity=10)

        self.stdout.write(self.style.SUCCESS(
            f'Successfully created {len(products_data)} sample products from {len(brands_data)} brands'))