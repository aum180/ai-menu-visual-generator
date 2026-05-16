import json

def get_nutritional_info(client, dish_name, cuisine_type):
    """Get nutritional information for a dish using"""
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "user",
                    "content": f"""For the {cuisine_type} dish "{dish_name}", provide estimated nutritional information in JSON format:
                    {{
                        "calories": "500",
                        "protein": "35g",
                        "carbs": "50g",
                        "fats": "25g",
                        "fiber": "5g"
                    }}
                    Base your estimates on typical restaurant portions and ingredients for this type of dish. Be realistic with the values."""
                }
            ],
            max_tokens=200,
        )
        nutrition_text = response.choices[0].message.content
        
        # Extract JSON from response
        json_start = nutrition_text.find('{')
        json_end = nutrition_text.rfind('}') + 1
        if json_start != -1 and json_end != -1:
            json_str = nutrition_text[json_start:json_end]
            nutrition_data = json.loads(json_str)
            return nutrition_data
        else:
            return {"calories": "N/A", "protein": "N/A", "carbs": "N/A", "fats": "N/A", "fiber": "N/A"}
        
    except Exception as e:
        return {"calories": "N/A", "protein": "N/A", "carbs": "N/A", "fats": "N/A", "fiber": "N/A"}