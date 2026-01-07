from flask import Flask, jsonify, request
from flask_cors import CORS
import random
import json

app = Flask(__name__)
CORS(app)

# Base template from the provided example
BASE_TEMPLATE = {
    "add_to_cart_button": {
        "post_data": "{\"action\":\"https:\\/\\/mcstaging.fahorro.com\\/checkout\\/cart\\/add\\/uenc\\/%25uenc%25\\/product\\/16058\\/\",\"data\":{\"product\":\"16058\",\"uenc\":\"%uenc%\"}}",
        "url": "https://mcstaging.fahorro.com/checkout/cart/add/uenc/%25uenc%25/product/16058/",
        "required_options": False
    },
    "add_to_compare_button": {
        "post_data": None,
        "url": "{\"action\":\"https:\\/\\/mcstaging.fahorro.com\\/catalog\\/product_compare\\/add\\/\",\"data\":{\"product\":\"16058\",\"uenc\":\"aHR0cHM6Ly9tY3N0YWdpbmcuZmFob3Jyby5jb20vcHJlc2NyaXB0aW9uL3NlYXJjaC9pbmRleA~~\"}}",
        "required_options": None
    },
    "price_info": {
        "final_price": 31,
        "max_price": 31,
        "max_regular_price": 31,
        "minimal_regular_price": 31,
        "special_price": None,
        "minimal_price": 31,
        "regular_price": 31,
        "formatted_prices": {
            "final_price": "<span class=\"price\">$31.00</span>",
            "max_price": "<span class=\"price\">$31.00</span>",
            "minimal_price": "<span class=\"price\">$31.00</span>",
            "max_regular_price": "<span class=\"price\">$31.00</span>",
            "minimal_regular_price": None,
            "special_price": None,
            "regular_price": "<span class=\"price\">$31.00</span>"
        },
        "extension_attributes": {
            "msrp": {
                "msrp_price": "<span class=\"price\">$0.00</span>",
                "is_applicable": "",
                "is_shown_price_on_gesture": "",
                "msrp_message": "",
                "explanation_message": "Our price is lower than the manufacturer's \"minimum advertised price.\""
            },
            "tax_adjustments": {
                "final_price": 31,
                "max_price": 31,
                "max_regular_price": 31,
                "minimal_regular_price": 31,
                "special_price": 31,
                "minimal_price": 31,
                "regular_price": 31,
                "formatted_prices": {
                    "final_price": "<span class=\"price\">$31.00</span>",
                    "max_price": "<span class=\"price\">$31.00</span>",
                    "minimal_price": "<span class=\"price\">$31.00</span>",
                    "max_regular_price": "<span class=\"price\">$31.00</span>",
                    "minimal_regular_price": None,
                    "special_price": "<span class=\"price\">$31.00</span>",
                    "regular_price": "<span class=\"price\">$31.00</span>"
                }
            },
            "weee_attributes": [],
            "weee_adjustment": "<span class=\"price\">$31.00</span>"
        }
    },
    "type": "simple",
    "is_salable": "1",
    "store_id": 4,
    "currency_code": "MXN",
    "extension_attributes": {
        "wishlist_button": {
            "post_data": None,
            "url": "{\"action\":\"https:\\/\\/mcstaging.fahorro.com\\/wishlist\\/index\\/add\\/\",\"data\":{\"product\":16058,\"uenc\":\"aHR0cHM6Ly9tY3N0YWdpbmcuZmFob3Jyby5jb20vcHJlc2NyaXB0aW9uL3NlYXJjaC9pbmRleA~~\"}}",
            "required_options": None
        },
        "review_html": "  <div class=\"product-reviews-summary short empty\"></div>",
        "brand": "",
        "categories": ["Farmacia"]
    },
    "prescription_quantity": "1"
}

PRODUCT_NAMES = [
    "Ibuprofeno 400 mg", "Aspirina 500 mg", "Loratadina 10 mg", "Vitamina C 1g",
    "Amoxicilina 500 mg", "Omeprazol 20 mg", "Naproxeno 250 mg", "Losartán 50 mg",
    "Metformina 850 mg", "Enalapril 10 mg"
]

@app.route('/products', methods=['GET'])
def get_products():
    count = request.args.get('n', default=1, type=int)
    results = []
    
    for _ in range(count):
        product_id = random.randint(10000, 20000)
        sku = str(random.randint(7500000000000, 7599999999999))
        name = random.choice(PRODUCT_NAMES)
        price = round(random.uniform(10.0, 500.0), 2)
        
        # Random image from placeholder service
        img_id = random.randint(1, 1000)
        img_url = f"https://picsum.photos/id/{img_id}/240/300"
        
        # Deep copy template
        obj = json.loads(json.dumps(BASE_TEMPLATE))
        
        obj["id"] = product_id
        obj["name"] = name
        obj["sku"] = sku
        obj["url"] = "https://mcstaging.fahorro.com/paracetamol-500-mg-oral-20-tabletas-marca-del-ahorro.html"
        
        # Update price info
        obj["price_info"]["final_price"] = price
        obj["price_info"]["max_price"] = price
        obj["price_info"]["regular_price"] = price
        for k in obj["price_info"]["formatted_prices"]:
            if obj["price_info"]["formatted_prices"][k] is not None:
                obj["price_info"]["formatted_prices"][k] = f"<span class=\"price\">${price:.2f}</span>"
        
        # Update extension attributes
        obj["extension_attributes"]["sku"] = sku
        
        # Update images
        obj["images"] = [
            {
                "url": img_url,
                "code": "recently_viewed_products_grid_content_widget",
                "height": 300,
                "width": 240,
                "label": name,
                "resized_width": 240,
                "resized_height": 300
            }
        ]
        
        results.append(obj)
        
    return jsonify(results)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
