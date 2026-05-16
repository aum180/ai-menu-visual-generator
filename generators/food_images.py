import streamlit as st
import base64

def generate_dish_image(client, dish_name, description, cuisine_type, image_style):
    """Generate an image for a specific dish using """

    # Style configuration based on cuisine type
    style_configs = {
        "Professional Food Photography": {
            "Lighting": "professional studio lighting with soft shadows",
            "Background": "clean white or neutral background",
            "composition": "centered plating with professional garnish",
            "quality": "restaurant-quality presentation, high-end food photography"
        },
        "Rustic Homestyle": {
            "lighting": "warm, natural lighting",
            "background": "rustic wooden table or textured surface",
            "composition": "casual, homestyle presentation",
            "quality": "conforting, homemade appearance with natural styling",
        },
        "Modern Minimalist": {
            "lighting": "clean, bright lighting",
            "background": "minimalist white or light gray background",
            "composition": "artistic plating with negative space",
            "quality": "contemporary, Instagram-worthy presentation",
        },
        "Vibrant Colorful": {
            "lighting": "bright, vibrant lighting that enhances colors",
            "background": "colorful or complementary background",
            "composition": "dynamic, eye-catching presentation",
            "quality": "bold, appetizing colors that pop",
        }
    }

    style_config = style_configs.get(image_style, style_configs["Professional Food Photography"])

    # Create detailed food photography prompt
    food_prompt = f"""
    Professional food photography of {dish_name} ({cuisine_type} cuisine). 
    Dish details: {description}
    Photography specifications:
    - {style_config.get('lighting', style_config.get('Lighting', ''))}
    - {style_config.get('background', style_config.get('Background', ''))}
    - {style_config.get('composition', '')}
    - {style_config.get('quality', '')}

    Style: Photorealistic, magazine-quality food photography that would be used in a high-end restaurant menus or food advertising.
    """

    try:
        result = client.images.generate(
            model="gpt-image-1",
            prompt=food_prompt,
            size="1024x1024",
            quality="standard",
            n=1
        )

        # Check if result is valid and has data
        if not result or not result.data or len(result.data) == 0:
            st.error(f"No image data returned for {dish_name}.")
            return None, None
        
        image_base64 = result.data[0].b64_json

        # Check if base64 data is valid
        if not image_base64:
            st.error(f"No base64 image data returned for {dish_name}.")
            return None, None
        
        image_bytes = base64.b64decode(image_base64)

        # Create a data URL for display purposes
        image_url = f"data:image/png;base64,{image_base64}"

        return image_url, image_bytes
    
    except Exception as e:
        st.error(f"Failed to generate image for {dish_name}: {str(e)}")
        return None, None