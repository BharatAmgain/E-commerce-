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
                'name': 'Nike Air Jordan 1',
                'slug': 'nike-air-jordan-1',
                'description': 'The iconic Air Jordan 1 combines classic style with modern basketball performance.',
                'price': 170.00,
                'category': categories['basketball-shoes'],
                'brand': brands['nike'],
                'gender': 'U',
                'featured': True,
                'image_id': '1606107557195-0e29a4b5b4aa'
            },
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
                'name': 'Vans Old Skool',
                'slug': 'vans-old-skool',
                'description': 'The iconic skate shoe with the classic side stripe.',
                'price': 60.00,
                'category': categories['casual-sneakers'],
                'brand': brands['vans'],
                'gender': 'U',
                'image_id': '1549298916-b41d501d3772'
            },
            {
                'name': 'Leather Oxford Dress Shoes',
                'slug': 'leather-oxford-dress-shoes',
                'description': 'Elegant and professional leather oxfords for formal occasions.',
                'price': 199.99,
                'category': categories['formal-shoes'],
                'brand': brands['nike'],
                'gender': 'M',
                'image_id': '1600185365483-26d7a4cc7519'
            },
            {
                'name': 'Adidas Adilette Slides',
                'slug': 'adidas-adilette-slides',
                'description': 'Comfortable and stylish slides for casual wear.',
                'price': 35.00,
                'category': categories['sandals-slides'],
                'brand': brands['adidas'],
                'gender': 'U',
                'image_id': '1600185365483-26d7a4cc7519'
            },
            {
                'name': 'Timberland Premium Boots',
                'slug': 'timberland-premium-boots',
                'description': 'Durable and stylish waterproof boots for all weather conditions.',
                'price': 220.00,
                'discount_price': 189.99,
                'category': categories['boots'],
                'brand': brands['nike'],
                'gender': 'M',
                'featured': True,
                'image_id': '1542292566-6c4b3b8c1c8a'
            },
            {
                'name': 'Reebok Nano X1',
                'slug': 'reebok-nano-x1',
                'description': 'Versatile training shoes for crossfit and gym workouts.',
                'price': 130.00,
                'category': categories['running-shoes'],
                'brand': brands['reebok'],
                'gender': 'U',
                'image_id': '1606107557195-0e29a4b5b4aa'
            },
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
        ]

        for product_data in products_data:
            image_id = product_data.pop('image_id', '1606107557195-0e29a4b5b4aa')
            product, created = Product.objects.get_or_create(
                slug=product_data['slug'],
                defaults=product_data
            )

            if created:
                # Add sizes
                sizes = ['7', '8', '9', '10', '11', '12'] if product_data['gender'] in ['M', 'U'] else ['5', '6', '7',
                                                                                                        '8', '9']
                for size in sizes:
                    ProductSize.objects.create(product=product, size=size, quantity=10)

        self.stdout.write(self.style.SUCCESS(f'Successfully created {len(products_data)} sample products'))