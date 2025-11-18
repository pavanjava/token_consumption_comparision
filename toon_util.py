from toon import encode

def get_commerce_validation_data():
    data = {
        "id": "prod_8k2m9n4p5q6r",
        "sku": "LPTOP-DEL-XPS15-9530-SLV",
        "name": "Dell XPS 15 9530 Laptop",
        "brand": "Dell",
        "category": "Laptops",
        "description": "Powerful 15.6-inch laptop with Intel Core i7 processor, 32GB RAM, and NVIDIA RTX 4050 graphics.",
        "price": {
            "regular": 2299.99,
            "sale": 1999.99,
            "currency": "USD"
        },
        "inventory": {
            "inStock": "true",
            "quantity": 47
        },
        "images": [
            "https://cdn.example.com/products/dell-xps-15-front.jpg",
            "https://cdn.example.com/products/dell-xps-15-side.jpg"
        ],
        "specifications": {
            "processor": "Intel Core i7-13700H",
            "memory": "32GB DDR5",
            "storage": "1TB SSD",
            "display": "15.6-inch OLED 3.5K",
            "graphics": "NVIDIA RTX 4050 6GB"
        },
        "rating": {
            "average": 4.6,
            "count": 287
        },
        "shipping": {
            "free": "true",
            "weight": "2.5kg"
        },
        "tags": ["premium", "gaming", "bestseller"],
        "status": "active",
        "createdAt": "2025-09-15T10:00:00Z"
    }

    toon_style = encode(data)

    return data, toon_style

def get_mini_commerce_validation_data():
    data = {
        "id": "prod_8k2m9n4p5q6r",
        "sku": "LPTOP-DEL-XPS15-9530-SLV",
        "name": "Dell XPS 15 9530 Laptop",
        "brand": "Dell",
        "category": "Laptops",
        "description": "Powerful 15.6-inch laptop with Intel Core i7 processor, 32GB RAM, and NVIDIA RTX 4050 graphics.",
        "regular": 2299.99,
        "sale": 1999.99,
        "currency": "USD"
    }
    toon_style = encode(data)
    return data, toon_style

def get_movie_validation_data():
    data = {
        "id": "movie_5h8j3k9m2p4q",
        "title": "The Quantum Paradox",
        "originalTitle": "The Quantum Paradox",
        "year": 2024,
        "releaseDate": "2024-07-15",
        "runtime": 142,
        "genre": ["Science Fiction", "Thriller", "Drama"],
        "director": {
            "name": "Sarah Chen",
            "id": "dir_001"
        },
        "cast": [
            {
                "id": 1,
                "name": "Michael Torres",
                "character": "Dr. James Cooper",
                "order": 1
            },
            {
                "id": 2,
                "name": "Emma Richardson",
                "character": "Dr. Lisa Wang",
                "order": 2
            },
            {
                "id": 3,
                "name": "David Kim",
                "character": "Agent Marcus Stone",
                "order": 3
            }
        ],
        "synopsis": "A brilliant physicist discovers a way to communicate across parallel universes, but soon realizes that some versions of reality are desperately trying to prevent him from succeeding.",
        "rating": {
            "average": 8.2,
            "count": 45328,
            "certification": "PG-13"
        },
        "poster": "https://cdn.example.com/posters/quantum-paradox.jpg",
        "trailer": "https://cdn.example.com/trailers/quantum-paradox-trailer.mp4",
        "language": "English",
        "country": "USA",
        "budget": 85000000,
        "boxOffice": 342000000,
        "awards": [
            "Best Visual Effects - Academy Awards 2025",
            "Best Original Score - Golden Globes 2025"
        ],
        "streamingPlatforms": [
            {
                "id":1,
                "name": "Netflix",
                "available": "true",
                "region": "US"
            },
            {
                "id":2,
                "name": "Amazon Prime",
                "available": "true",
                "region": "Worldwide"
            }
        ],
        "status": "released",
        "createdAt": "2024-01-10T09:00:00Z"
    }
    toon_style = encode(data)
    return data, toon_style

def get_mini_movie_validation_data():
    data = {
        "id": "movie_5h8j3k9m2p4q",
        "title": "The Quantum Paradox",
        "originalTitle": "The Quantum Paradox",
        "year": 2024,
        "releaseDate": "2024-07-15",
        "runtime": 142,
        "genre": ["Science Fiction", "Thriller", "Drama"],
        "poster": "https://cdn.example.com/posters/quantum-paradox.jpg",
        "trailer": "https://cdn.example.com/trailers/quantum-paradox-trailer.mp4",
        "language": "English",
        "country": "USA",
        "budget": 85000000,
        "boxOffice": 342000000
    }
    toon_style = encode(data)
    return data, toon_style

# if __name__ == "__main__":
#     _data, _toon_style = get_validation_data()
#     print(_toon_style)
