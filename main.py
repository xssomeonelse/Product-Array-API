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
    
    for i in range(count):
        product_id = random.randint(10000, 20000)
        sku = str(random.randint(7500000000000, 7599999999999))
        name = random.choice(PRODUCT_NAMES)
        price = round(random.uniform(50.0, 500.0), 2)
        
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
        
        # Set special price for the first item
        if i == 0:
            special_price = round(price * 0.8, 2)
            obj["price_info"]["special_price"] = special_price
            obj["price_info"]["final_price"] = special_price
            obj["price_info"]["formatted_prices"]["special_price"] = f"<span class=\"price\">${special_price:.2f}</span>"
            obj["price_info"]["formatted_prices"]["final_price"] = f"<span class=\"price\">${special_price:.2f}</span>"
            
        for k in obj["price_info"]["formatted_prices"]:
            if obj["price_info"]["formatted_prices"][k] is not None:
                # If we already set it for special/final in the first item, don't overwrite with regular price
                if not (i == 0 and k in ["special_price", "final_price"]):
                    obj["price_info"]["formatted_prices"][k] = f"<span class=\"price\">${price:.2f}</span>"
        
        # Update extension attributes
        obj["extension_attributes"]["sku"] = sku
        
        # Update images
        obj["images"] = [
            {
                "url": "https://mcstaging.fahorro.com/media/catalog/product/7/5/7502223709225_1.png?width=240&height=300&canvas=240,300&optimize=medium&fit=bounds&format=jpeg",
                "code": "recently_viewed_products_grid_content_widget",
                "height": 300,
                "width": 240,
                "label": "Paracetamol 500 mg Oral 20 tabletas Marca del Ahorro",
                "resized_width": 240,
                "resized_height": 300
            },
            {
                "url": "https://mcstaging.fahorro.com/media/catalog/product/7/5/7502223709225_1.png?width=270&height=340&canvas=270,340&optimize=medium&fit=bounds&format=jpeg",
                "code": "recently_viewed_products_list_content_widget",
                "height": 340,
                "width": 270,
                "label": "Paracetamol 500 mg Oral 20 tabletas Marca del Ahorro",
                "resized_width": 270,
                "resized_height": 340
            },
            {
                "url": "https://mcstaging.fahorro.com/media/catalog/product/7/5/7502223709225_1.png?width=75&height=90&canvas=75,90&optimize=medium&fit=bounds&format=jpeg",
                "code": "recently_viewed_products_images_names_widget",
                "height": 90,
                "width": 75,
                "label": "Paracetamol 500 mg Oral 20 tabletas Marca del Ahorro",
                "resized_width": 75,
                "resized_height": 90
            },
            {
                "url": "https://mcstaging.fahorro.com/media/catalog/product/7/5/7502223709225_1.png?width=240&height=300&canvas=240,300&optimize=medium&fit=bounds&format=jpeg",
                "code": "recently_compared_products_grid_content_widget",
                "height": 300,
                "width": 240,
                "label": "Paracetamol 500 mg Oral 20 tabletas Marca del Ahorro",
                "resized_width": 240,
                "resized_height": 300
            },
            {
                "url": "https://mcstaging.fahorro.com/media/catalog/product/7/5/7502223709225_1.png?width=270&height=340&canvas=270,340&optimize=medium&fit=bounds&format=jpeg",
                "code": "recently_compared_products_list_content_widget",
                "height": 340,
                "width": 270,
                "label": "Paracetamol 500 mg Oral 20 tabletas Marca del Ahorro",
                "resized_width": 270,
                "resized_height": 340
            },
            {
                "url": "https://mcstaging.fahorro.com/media/catalog/product/7/5/7502223709225_1.png?width=75&height=90&canvas=75,90&optimize=medium&fit=bounds&format=jpeg",
                "code": "recently_compared_products_images_names_widget",
                "height": 90,
                "width": 75,
                "label": "Paracetamol 500 mg Oral 20 tabletas Marca del Ahorro",
                "resized_width": 75,
                "resized_height": 90
            },
            {
                "url": "https://mcstaging.fahorro.com/media/catalog/product/7/5/7502223709225_1.png?width=48&height=48&canvas=48,48&optimize=medium&fit=bounds&format=jpeg",
                "code": "most_purchased_products_grid",
                "height": 48,
                "width": 48,
                "label": "Paracetamol 500 mg Oral 20 tabletas Marca del Ahorro",
                "resized_width": 48,
                "resized_height": 48
            },
            {
                "url": "https://mcstaging.fahorro.com/media/catalog/product/7/5/7502223709225_1.png?width=240&height=300&canvas=240,300&optimize=medium&fit=bounds&format=jpeg",
                "code": "prescriptions_content_grid",
                "height": 300,
                "width": 240,
                "label": "Paracetamol 500 mg Oral 20 tabletas Marca del Ahorro",
                "resized_width": 240,
                "resized_height": 300
            },
            {
                "url": "https://mcstaging.fahorro.com/media/catalog/product/7/5/7502223709225_1.png?width=240&height=300&canvas=240,300&optimize=medium&fit=bounds&format=jpeg",
                "code": "product_recommendations_popup_content_widget_grid",
                "height": 300,
                "width": 240,
                "label": "Paracetamol 500 mg Oral 20 tabletas Marca del Ahorro",
                "resized_width": 240,
                "resized_height": 300
            },
            {
                "url": "https://mcstaging.fahorro.com/media/catalog/product/7/5/7502223709225_1.png?width=140&height=140&canvas=140,140&optimize=medium&fit=bounds&format=jpeg",
                "code": "recommended_related_products_list",
                "height": 140,
                "width": 140,
                "label": "Paracetamol 500 mg Oral 20 tabletas Marca del Ahorro",
                "resized_width": 140,
                "resized_height": 140
            },
            {
                "url": "https://mcstaging.fahorro.com/media/catalog/product/7/5/7502223709225_1.png?width=140&height=140&canvas=140,140&optimize=medium&fit=bounds&format=jpeg",
                "code": "recommended_upsell_products_list",
                "height": 140,
                "width": 140,
                "label": "Paracetamol 500 mg Oral 20 tabletas Marca del Ahorro",
                "resized_width": 140,
                "resized_height": 140
            },
            {
                "url": "https://mcstaging.fahorro.com/media/catalog/product/7/5/7502223709225_1.png?width=140&height=140&canvas=140,140&optimize=medium&fit=bounds&format=jpeg",
                "code": "recommended_products_home_list",
                "height": 140,
                "width": 140,
                "label": "Paracetamol 500 mg Oral 20 tabletas Marca del Ahorro",
                "resized_width": 140,
                "resized_height": 140
            }
        ]
        
        results.append(obj)
        
    return jsonify(results)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
