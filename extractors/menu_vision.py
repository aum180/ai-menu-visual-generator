import base64
import json

def extract_menuimage_data(client, image_file):
    """Extract text from uploaded menu image using GPT-4 Vision response."""
    try:
        # Convert text uploaded file to access
        image_bytes = image_file.read()
        base64_image = base64.b64encode(image_bytes).decode('utf-8')

        # Reset file pointer
        image_file.seek(0)

        response = client.chat.completions.create(
            model="gpt-4o",
            messages=
            [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": """Please extract all menu items from this image and organize them in a structured format. For each item, extract:
                            1. Item Name
                            2. Description
                            3. Price
                            4. Category (appetizers, mains, desserts, beverages, etc.)

                            Format your response as a JSON array structured like this:
                            {
                                "restaurant_name": "Item Name",
                                "cuisine_type": "Italian/Chinese/Mexican/Continental/etc (best guess)",
                                "categories": {
                                    "Appetizers": [
                                        {
                                            "name": "Item Name",
                                            "description": "Description",
                                            "price": "$X.XX"
                                        }
                                    ],
                                    "Main Courses": [
                                        {
                                            "name": "Item Name",
                                            "description": "Description",
                                            "price": "$X.XX"
                                        }
                                    ]
                                }
                            }

                            If you can't determine the category, group similar items together. Be as accurate as possible with the text extraction."""
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{base64_image}"
                            }
                        }
                    ]
                }
            ],
            max_tokens=2000,
        )   

        # Parse the JSON response
        menu_text = response.choices[0].message.content

        # Clean the response and extract JSON
        json_start = menu_text.find('{')
        json_end = menu_text.rfind('}') + 1
        if json_start != -1 and json_end != -1:
            json_str = menu_text[json_start:json_end]
            menu_data = json.loads(json_str)
            return menu_data
        else:
            return {"error": "Could not parse menu structure", "raw_text": menu_text}
        
    except Exception as e:
        return {"error": f"Failed to extract menu data: {str(e)}"}