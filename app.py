import streamlit as st
from openai import OpenAI
from datetime import datetime
import re

# Import from our custom folders
from extractors import extract_menuimage_data
from generators import get_nutritional_info, generate_dish_image

# Page configuration
st.set_page_config(
    page_title="Menu to Food Image Generator", 
    layout="wide",
    page_icon="🍽️"
)

# API Key input Section
st.sidebar.header("### OpenAI API Key")
api_key_input = st.text_input(
    "Enter your OpenAI API Key:",
    type="password",
    placeholder="sk-...",
    help="Get your API key from https://platform.openai.com/account/api-keys"
)

# Initialize OpenAI client with UI Input
client = None
if api_key_input:
    try:
        client = OpenAI(api_key=api_key_input)
        st.sidebar.success("API Key is provided successfully!")
    except Exception as e:
        st.error(f"Invalid API Key: {e}")
        st.stop()

# Main UI
st.title("AI Menu to Food Image Generator")
st.markdown("Transform your text-only menu into a stunning visual menu with food photos and nutritional information!")

# Only show main interface if API key is provided
if client:
    st.markdown('### Upload an image of your menu to extract dish information and generate food images. Make sure the menu is clear and well-lit for best results.')
    st.markdown("Upload a photo of your text-only menu and we'll extract all items automatically!")

    uploaded_file = st.file_uploader(
        "Choose a menu image (JPEG/PNG)", 
        type=["jpg", "jpeg", "png"],
        help="Upload a clear photo of your menu."
    )

    if uploaded_file is not None:
        # Display uploaded image
        st.image(uploaded_file, caption="Uploaded Menu Image", width=400)

        if st.button("Extract Menu and Generate Images", type="primary"):
            with st.spinner("Extracting menu data and generating images..."):
                # Call the function imported from extractors/menu_vision.py
                menu_data = extract_menuimage_data(client, uploaded_file)

                if "error" in menu_data:
                    st.error(f"Error: {menu_data['error']}")
                    if "raw_text" in menu_data:
                        st.text_area("Raw extracted text", menu_data["raw_text"], height=200)
                else:
                    st.success(f"Menu items extracted successfully!")
                    st.session_state.menu_data = menu_data

                    # Display extracted menu structure
                    st.markdown("### Extracted Menu Structure")

                    col1, col2 = st.columns([2, 1])

                    with col1:
                        st.markdown(f"#### Restaurant: {menu_data.get('restaurant_name', 'Not detected')}")
                        st.markdown(f"#### Cuisine Type: {menu_data.get('cuisine_type', 'Not detected')}")

                        for category, items in menu_data.get("categories", {}).items():
                            st.markdown(f"**{category}:**")
                            for item in items:
                                st.markdown(f"- {item['name']} - {item.get('price', 'N/A')}")
                                if item.get("description"):
                                    st.markdown(f"  * {item['description']}*")

                    with col2:
                        st.markdown("### 📊 Menu Statistics")
                        total_items = sum(len(items) for items in menu_data.get("categories", {}).values())
                        st.metric("Total Dishes", total_items)
                        st.metric("Categories", len(menu_data.get("categories", {})))

    # Menu processing and generation section
    if "menu_data" in st.session_state:
        st.markdown("---")
        st.markdown("### 🎨 Generate Dish Images and Nutritional Information")

        # Configuration options
        col1, col2, col3 = st.columns(3)

        with col1:
            image_style = st.selectbox(
                "Food Photo Style",
                [
                    "Professional Food Photography", 
                    "Rustic Homestyle", 
                    "Modern Minimalist", 
                    "Vibrant Colorful"
                ],
                help="Choose the style for the generated food images."
            )

        with col2:
            layout_style = st.selectbox(
                "Food Description Display",
                [
                    "Show Descriptions", 
                    "Hide Descriptions", 
                    "Short Descriptions Only"
                ],
                help="Choose how to display food descriptions."
            )

        with col3:
            include_nutrition = st.checkbox(
                "Include Nutritional Information",
                value=True,
                help="Add calories and nutritional information to each dish"
            )

        # Generate visual menu
        if st.button("Generate Complete Visual Menu", type="primary", use_container_width=True):
            menu_data = st.session_state.menu_data

            with st.spinner("🎨 Creating your visual menu... This may take several minutes as we generate food photos for each item."):

                # Progress tracking
                progress_bar = st.progress(0)
                status_text = st.empty()

                dish_images = {}
                nutritional_data = {}

                # Get all dishes
                all_dishes = []
                for category, items in menu_data.get("categories", {}).items():
                    for item in items:
                        all_dishes.append((category, item))
                
                total_dishes = len(all_dishes)

                # Generate images and nutritional info for each dish
                for i, (category, item) in enumerate(all_dishes):
                    dish_name = item['name']
                    description = item.get('description', '')
                    
                    status_text.text(f"Generating food photo for: {dish_name}")

                    # Generate dish image (from generators folder)
                    image_url, image_bytes = generate_dish_image(
                        client,
                        dish_name, 
                        description, 
                        menu_data.get("cuisine_type", "general"), 
                        image_style
                    )

                    if image_url:
                        dish_images[dish_name] = {
                            "url": image_url,
                            "bytes": image_bytes                
                        }

                    # Get nutritional information (from generators folder)
                    if include_nutrition:
                        nutrition_info = get_nutritional_info(
                            client, 
                            dish_name, 
                            menu_data.get("cuisine_type", "Fine Dining")
                        )
                        nutritional_data[dish_name] = nutrition_info

                    # Update progress
                    progress_bar.progress((i + 1) / total_dishes)

                progress_bar.progress(1.0)
                status_text.text("Visual menu generation complete! 🎉")

                # Display results
                st.markdown("### 🎯 Your Visual Menu Results")

                # Show individual dish photos
                st.markdown("### Generated Dish Images with Nutritional Information")

                for category, items in menu_data.get("categories", {}).items():
                    st.markdown(f"**{category}:**")
                    cols = st.columns(min(len(items), 3))

                    for idx, item in enumerate(items):
                        dish_name = item['name']
                        cols_index = idx % 3

                        with cols[cols_index]:
                            if dish_name in dish_images:
                                st.image(
                                    dish_images[dish_name]['url'], 
                                    caption=f"{dish_name} - {item.get('price', '')}", 
                                    use_container_width=True
                                )

                                if include_nutrition and dish_name in nutritional_data:
                                    nutrition = nutritional_data[dish_name]
                                    st.markdown(
                                        f"**Nutritional Info:** {nutrition.get('calories', 'N/A')} cal, {nutrition.get('protein', 'N/A')} protein"
                                    )

                                if item.get('description'):
                                    st.markdown(f"*{item['description']}*")

                # Download options
                st.markdown("### 📤 Download Individual Dish Images")

                # Create download options for each dish image
                download_cols = st.columns(3)
                col_count = 0

                timestamp = datetime.now().strftime("%Y%m%d%H%M%S")

                for category, items in menu_data.get("categories", {}).items():
                    st.markdown(f"**Download {category} Photos:**")
                    for item in items:
                        dish_name = item['name']
                        if dish_name in dish_images:
                            clean_name = re.sub(r'[^a-zA-Z0-9]+', '_', dish_name)

                            with download_cols[col_count % 3]:
                                st.download_button(
                                    f" {dish_name}",
                                    dish_images[dish_name]['bytes'],
                                    file_name=f"{clean_name}_{timestamp}.png",
                                    mime="image/png",
                                    help=f"Download {dish_name} photo",
                                    use_container_width=True
                                )
                            col_count += 1

                restaurant_name_clean = re.sub(r'[^a-zA-Z0-9]+', '_', menu_data.get("restaurant_name", "menu"))

                st.markdown("### 📥 Download Menu Report")

                col_download1, col_download2 = st.columns(2)

                with col_download1:
                    st.markdown("** 📷 Bulk Download:**")
                    st.info("Individual images available above, or use menu report for complete details.")

                with col_download2:
                    # Create summary report
                    menu_summary = f""" VISUAL MENU GENERATION REPORT
Restaurant: {menu_data.get('restaurant_name', 'N/A')}
Cuisine Type: {menu_data.get('cuisine_type', 'N/A')}
Image Style: {image_style}
Food Description Display: {layout_style}
Nutritional Info: {'Included' if include_nutrition else 'Not Included'}

Menu Items Generated: 
"""
                    
                    for category, items in menu_data.get("categories", {}).items():
                        menu_summary += f"\n{category}:\n"
                        for item in items:
                            menu_summary += f"- {item['name']} - {item.get('price', 'N/A')}\n"
                            if include_nutrition and item['name'] in nutritional_data:
                                nutrition = nutritional_data[item['name']]
                                menu_summary += f"  * Nutritional Info: {nutrition.get('calories', 'N/A')} cal, {nutrition.get('protein', 'N/A')} protein\n"

                    menu_summary += f"""
Generation Statistics:
- Total Items: {sum(len(items) for items in menu_data.get("categories", {}).values())}
- Categories: {len(menu_data.get("categories", {}))}
- Food Photos Generated: {len(dish_images)}
- Processing time: Several minutes

Files Included:
- Individual dish images (available for download above)
- Nutritional information for each dish (if selected)

Usage Recommendations:
- Use individual photos for online menus and delivery apps
- Share on social media to showcase specific dishes
- Use for promotional materials and advertising
- Update photos seasonally or when menu changes to keep content fresh
"""
                    
                    st.download_button(
                        "Download Menu Report",
                        menu_summary,
                        file_name=f"menu_report_{restaurant_name_clean}_{timestamp}.txt",
                        mime="text/plain",
                        help="Download detailed generation report",
                        use_container_width=True
                    )

else:
    st.info("👆 Please enter your OpenAI API key in the sidebar to get started.")

    # Showcase features when no API key is provided
    st.markdown("""
    ## Transform Your Menu with AI
    
    ###  **Upload Your Menu Image**
    - Take a picture of your text-only menu
    - AI automatically extracts dish names, descriptions, prices, and categories
    - Works with handwritten or printed menus
                
    ### **Generate Professional Food Photos**
    - AI creates stunning, photorealistic images for every dish
    - Multiple photography styles avaliable
    - Professsional restaurant-quality images
                
    ### **Add Nutritional Information**
    - Automatic calorie and nutrition estimates for each dish
    - Protein, carbs, fats, and fiber information included
    - Helps customers make informed choices and promotes healthier options            

    ###  **Create Complete Visual Menus**
    - Professional menu layout design
    - Multiple style options (Modern, Classic, Vibrant)
    - Ready for print and digital use (websites, social media, delivery apps)

    ###  **Save Thousands in Costs**
    - **Food Photography**: $50-300 per dish
    - **Menu Design**: $500-2000 
    - **Nutritional Analysis**: $200-800
    - **Total Savings**: $1500+ per menu

    ### **Perfect For:**
    - Restaurants and cafes
    - Food trucks and catering businesses
    - Hotel and resort dining
    - Delivery app listings
    - Social media marketing and advertising      
                
    """)

# Footer
st.markdown("---")
st.markdown("*Created by Aum Tripathi | Powered by OpenAI's GPT-4 and GPT-4 Vision | Built for Restaurant Success*")