````markdown
# AI Menu Visual Generator 🍽️

Transform any text-based restaurant menu into a visually rich, professional menu experience using multimodal AI.

This application uses OpenAI Vision and Image Generation models to automatically:
- extract menu items from uploaded menu images
- generate realistic food photography
- estimate nutritional information
- create downloadable visual menu assets

Designed for restaurants, cafes, food delivery businesses, and hospitality brands looking to modernize menus without expensive photography or design services.

---

# ✨ Features

## 📸 AI Menu Extraction
Upload a menu image and automatically extract:
- dish names
- descriptions
- prices
- menu categories
- cuisine type

Powered by **GPT-4o Vision**.

---

## 🍔 AI Food Photography Generation
Generate photorealistic food images for every dish using AI.

Supports multiple photography styles:
- Professional Food Photography
- Rustic Homestyle
- Modern Minimalist
- Vibrant Colorful

Powered by **GPT-Image-1**.

---

## 🥗 Nutritional Analysis
Automatically estimate:
- calories
- protein
- carbohydrates
- fats

Powered by **GPT-4o-mini**.

---

## 📥 Downloadable Assets
Generate:
- downloadable dish images
- menu reports
- structured visual menu content

Perfect for:
- restaurant websites
- food delivery apps
- social media marketing
- digital menus
- promotional campaigns

---

# 🚀 Business Value

Traditional restaurant visual branding is expensive:

| Service | Traditional Cost |
|---|---|
| Food Photography | $50–200 per dish |
| Menu Design | $500–2,000 |
| Nutritional Analysis | $300–800 |

## Estimated Total Savings
💰 **$1,800 – $6,800 per menu**

This platform automates the entire workflow in minutes using AI.

---

# 🧠 AI Models Used

| Model | Purpose |
|---|---|
| GPT-4o Vision | Menu text extraction |
| GPT-Image-1 | Food image generation |
| GPT-4o-mini | Nutritional analysis |

---

# 🏗️ Project Architecture

```plaintext
Menu Image Upload
        ↓
GPT-4o Vision
(Menu Extraction)
        ↓
Structured JSON Menu Data
        ↓
 ┌───────────────────────┐
 │                       │
 ↓                       ↓
GPT-Image-1         GPT-4o-mini
(Food Images)       (Nutrition Data)
 │                       │
 └──────────┬────────────┘
            ↓
   Visual Menu Generation
            ↓
 Downloadable Assets & Reports
```

---

# 📂 Project Structure

```plaintext
ai-menu-visual-generator/
├── app.py
├── extractors/
│   ├── __init__.py
│   └── menu_vision.py
└── generators/
    ├── __init__.py
    ├── food_images.py
    └── nutrition_data.py
```

---

# 🛠️ Tech Stack

## Frontend
- Streamlit

## AI & APIs
- OpenAI API
- GPT-4o Vision
- GPT-Image-1
- GPT-4o-mini

## Backend / Processing
- Python
- JSON Processing
- Base64 Image Encoding

---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone https://github.com/your-username/ai-menu-visual-generator.git
cd ai-menu-visual-generator
```

---

## 2. Create Virtual Environment

### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 OpenAI API Setup

Create a `.env` file in the root directory:

```plaintext
OPENAI_API_KEY=your_api_key_here
```

Or enter your API key directly in the Streamlit sidebar.

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

---

# 📸 Example Workflow

## Step 1 — Upload Menu

Upload any restaurant menu image.

✅ Printed menus  
✅ Digital menus  
✅ Clear mobile photos  

---

## Step 2 — AI Extraction

The application automatically extracts:
- menu sections
- dish names
- descriptions
- pricing

---

## Step 3 — Generate Food Images

AI creates professional food photography for each dish.

---

## Step 4 — Nutritional Analysis

Automatically generates estimated nutrition data.

---

## Step 5 — Download Results

Download:
- dish images
- visual menu assets
- menu report

---

# 📈 Potential Use Cases

- Restaurants & Cafes
- Food Trucks
- Hospitality Businesses
- Hotel Dining
- Delivery Apps
- Social Media Food Marketing
- AI Menu Automation Platforms

---

# 🔮 Future Improvements

- PDF visual menu export
- Multi-language menu support
- Bulk ZIP image downloads
- Restaurant branding themes
- Fine-tuned cuisine-specific prompts
- Cloud deployment
- User authentication
- Database integration

---

# 📊 Key Technical Highlights

✅ Multimodal AI pipeline  
✅ Vision-based OCR extraction  
✅ AI image synthesis  
✅ Structured JSON workflows  
✅ Prompt engineering  
✅ Streamlit UI development  
✅ End-to-end AI product workflow  

---

# 👨‍💻 Author

## Aum Tripathi

AI/ML Developer building intelligent systems, multimodal AI workflows, and real-world AI applications.

---

# 📜 License

This project is licensed under the MIT License.

---

# ⭐ If You Like This Project

If you found this project interesting or useful:
- Star the repository
- Fork the project
- Share feedback or improvements

Contributions and suggestions are always welcome.
````
