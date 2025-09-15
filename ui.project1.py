import gradio as gr
import os
import json
import datetime
import torch
from torchvision import transforms, models
from PIL import Image
from homelyharvest import homelyharvest_chatbot

# Load branding details
with open(os.path.join(os.path.dirname(__file__), "branding.json"), encoding="utf-8") as f:
    brand_info = json.load(f)["brand"]

primary_color = brand_info["colors"]["primary"]
secondary_color = brand_info["colors"]["secondary"]

# 🌱 Crop calendar for 12 months across Indian states
crop_calendar = {
    "Tamil Nadu": {
        "January": ["Tomato 🍅", "Brinjal 🍆", "Coriander 🌿"],
        "February": ["Chillies 🌶️", "Spinach 🥬", "Radish 🥕"],
        "March": ["Cucumber 🥒", "Fenugreek 🌿", "Okra 🟢"],
        "April": ["Pumpkin 🎃", "Beans 🫘", "Mint 🌱"],
        "May": ["Bottle Gourd 🥒", "Amaranth 🌿", "Chillies 🌶️"],
        "June": ["Snake Gourd 🐍", "Coriander 🌿", "Brinjal 🍆"],
        "July": ["Tomato 🍅", "Spinach 🥬", "Ridge Gourd 🎋"],
        "August": ["Okra 🟢", "Radish 🥕", "Mint 🌱"],
        "September": ["Ridge Gourd 🎋", "Cucumber 🥒", "Spinach 🥬"],
        "October": ["Beans 🫘", "Carrot 🥕", "Coriander 🌿"],
        "November": ["Brinjal 🍆", "Chillies 🌶️", "Fenugreek 🌿"],
        "December": ["Tomato 🍅", "Spinach 🥬", "Radish 🥕"]
    },
    "Kerala": {
        "January": ["Cabbage 🥬", "Beetroot ❤️", "Green Gram 🌱"],
        "February": ["Tomato 🍅", "Spinach 🥬", "Radish 🥕"],
        "March": ["Pumpkin 🎃", "Beans 🫘", "Mint 🌱"],
        "April": ["Snake Gourd 🐍", "Amaranth 🌿", "Okra 🟢"],
        "May": ["Okra 🟢", "Spinach 🥬", "Coriander 🌿"],
        "June": ["Ridge Gourd 🎋", "Beans 🫘", "Spinach 🥬"],
        "July": ["Cucumber 🥒", "Beans 🫘", "Pumpkin 🎃"],
        "August": ["Okra 🟢", "Spinach 🥬", "Coriander 🌿"],
        "September": ["Snake Gourd 🐍", "Amaranth 🌿", "Pumpkin 🎃"],
        "October": ["Fenugreek 🌿", "Spinach 🥬", "Carrot 🥕"],
        "November": ["Coriander 🌿", "Carrot 🥕", "Tomato 🍅"],
        "December": ["Spinach 🥬", "Radish 🥕", "Cabbage 🥬"]
    },
    "Karnataka": {
        "January": ["Spinach 🥬", "Tomato 🍅", "Carrot 🥕"],
        "February": ["Radish 🥕", "Fenugreek 🌿", "Spinach 🥬"],
        "March": ["Chillies 🌶️", "Tomato 🍅", "Beans 🫘"],
        "April": ["Brinjal 🍆", "Cucumber 🥒", "Mint 🌱"],
        "May": ["Pumpkin 🎃", "Okra 🟢", "Spinach 🥬"],
        "June": ["Bottle Gourd 🥒", "Amaranth 🌿", "Chillies 🌶️"],
        "July": ["Cucumber 🥒", "Beans 🫘", "Pumpkin 🎃"],
        "August": ["Okra 🟢", "Spinach 🥬", "Coriander 🌿"],
        "September": ["Ridge Gourd 🎋", "Cucumber 🥒", "Spinach 🥬"],
        "October": ["Radish 🥕", "Beans 🫘", "Fenugreek 🌿"],
        "November": ["Tomato 🍅", "Brinjal 🍆", "Beans 🫘"],
        "December": ["Spinach 🥬", "Radish 🥕", "Coriander 🌿"]
    },
    "Andhra Pradesh": {
        "January": ["Tomato 🍅", "Mint 🌱", "Spinach 🥬"],
        "February": ["Radish 🥕", "Beans 🫘", "Fenugreek 🌿"],
        "March": ["Cucumber 🥒", "Chillies 🌶️", "Mint 🌱"],
        "April": ["Brinjal 🍆", "Cucumber 🥒", "Mint 🌱"],
        "May": ["Pumpkin 🎃", "Okra 🟢", "Spinach 🥬"],
        "June": ["Bottle Gourd 🥒", "Amaranth 🌿", "Chillies 🌶️"],
        "July": ["Cucumber 🥒", "Beans 🫘", "Pumpkin 🎃"],
        "August": ["Okra 🟢", "Spinach 🥬", "Coriander 🌿"],
        "September": ["Ridge Gourd 🎋", "Cucumber 🥒", "Spinach 🥬"],
        "October": ["Radish 🥕", "Beans 🫘", "Fenugreek 🌿"],
        "November": ["Coriander 🌿", "Carrot 🥕", "Tomato 🍅"],
        "December": ["Brinjal 🍆", "Spinach 🥬", "Radish 🥕"]
    },
    "Telangana": {
        "January": ["Spinach 🥬", "Carrot 🥕", "Cabbage 🥬"],
        "February": ["Tomato 🍅", "Spinach 🥬", "Coriander 🌿"],
        "March": ["Chillies 🌶️", "Mint 🌱", "Beans 🫘"],
        "April": ["Brinjal 🍆", "Cucumber 🥒", "Mint 🌱"],
        "May": ["Pumpkin 🎃", "Okra 🟢", "Spinach 🥬"],
        "June": ["Bottle Gourd 🥒", "Amaranth 🌿", "Chillies 🌶️"],
        "July": ["Cucumber 🥒", "Beans 🫘", "Pumpkin 🎃"],
        "August": ["Okra 🟢", "Spinach 🥬", "Coriander 🌿"],
        "September": ["Ridge Gourd 🎋", "Cucumber 🥒", "Spinach 🥬"],
        "October": ["Radish 🥕", "Beans 🫘", "Fenugreek 🌿"],
        "November": ["Coriander 🌿", "Carrot 🥕", "Tomato 🍅"],
        "December": ["Spinach 🥬", "Radish 🥕", "Cabbage 🥬"]
    },
    "Maharashtra": {
        "January": ["Cabbage 🥬", "Tomato 🍅", "Fenugreek 🌿"],
        "February": ["Tomato 🍅", "Spinach 🥬", "Radish 🥕"],
        "March": ["Chillies 🌶️", "Mint 🌱", "Beans 🫘"],
        "April": ["Brinjal 🍆", "Cucumber 🥒", "Mint 🌱"],
        "May": ["Pumpkin 🎃", "Okra 🟢", "Spinach 🥬"],
        "June": ["Bottle Gourd 🥒", "Amaranth 🌿", "Chillies 🌶️"],
        "July": ["Cucumber 🥒", "Beans 🫘", "Pumpkin 🎃"],
        "August": ["Okra 🟢", "Spinach 🥬", "Coriander 🌿"],
        "September": ["Ridge Gourd 🎋", "Cucumber 🥒", "Spinach 🥬"],
        "October": ["Fenugreek 🌿", "Spinach 🥬", "Carrot 🥕"],
        "November": ["Tomato 🍅", "Brinjal 🍆", "Beans 🫘"],
        "December": ["Brinjal 🍆", "Spinach 🥬", "Radish 🥕"]
    },
    "West Bengal": {
    "January": ["Spinach 🥬", "Carrot 🥕", "Cabbage 🥬"],
    "February": ["Radish 🥕", "Spinach 🥬", "Coriander 🌿"],
    "March": ["Tomato 🍅", "Chillies 🌶️", "Mint 🌱"],
    "April": ["Brinjal 🍆", "Cucumber 🥒", "Mint 🌱"],
    "May": ["Pumpkin 🎃", "Okra 🟢", "Spinach 🥬"],
    "June": ["Bottle Gourd 🥒", "Amaranth 🌿", "Chillies 🌶️"],
    "July": ["Cucumber 🥒", "Beans 🫘", "Pumpkin 🎃"],
    "August": ["Okra 🟢", "Spinach 🥬", "Coriander 🌿"],
    "September": ["Ridge Gourd 🎋", "Cucumber 🥒", "Spinach 🥬"],
    "October": ["Fenugreek 🌿", "Spinach 🥬", "Carrot 🥕"],
    "November": ["Tomato 🍅", "Brinjal 🍆", "Beans 🫘"],
    "December": ["Spinach 🥬", "Radish 🥕", "Cabbage 🥬"]
    },
    "Uttar Pradesh": {
    "January": ["Carrot 🥕", "Spinach 🥬", "Cabbage 🥬"],
    "February": ["Radish 🥕", "Spinach 🥬", "Coriander 🌿"],
    "March": ["Tomato 🍅", "Chillies 🌶️", "Mint 🌱"],
    "April": ["Brinjal 🍆", "Cucumber 🥒", "Mint 🌱"],
    "May": ["Pumpkin 🎃", "Okra 🟢", "Spinach 🥬"],
    "June": ["Bottle Gourd 🥒", "Amaranth 🌿", "Chillies 🌶️"],
    "July": ["Cucumber 🥒", "Beans 🫘", "Pumpkin 🎃"],
    "August": ["Okra 🟢", "Spinach 🥬", "Coriander 🌿"],
    "September": ["Ridge Gourd 🎋", "Cucumber 🥒", "Spinach 🥬"],
    "October": ["Fenugreek 🌿", "Spinach 🥬", "Carrot 🥕"],
    "November": ["Tomato 🍅", "Brinjal 🍆", "Beans 🫘"],
    "December": ["Radish 🥕", "Fenugreek 🌿", "Coriander 🌿"]
    },
    "Punjab": {
    "January": ["Carrot 🥕", "Spinach 🥬", "Cabbage 🥬"],
    "February": ["Radish 🥕", "Spinach 🥬", "Coriander 🌿"],
    "March": ["Tomato 🍅", "Chillies 🌶️", "Mint 🌱"],
    "April": ["Brinjal 🍆", "Cucumber 🥒", "Mint 🌱"],
    "May": ["Pumpkin 🎃", "Okra 🟢", "Spinach 🥬"],
    "June": ["Bottle Gourd 🥒", "Amaranth 🌿", "Chillies 🌶️"],
    "July": ["Cucumber 🥒", "Beans 🫘", "Pumpkin 🎃"],
    "August": ["Okra 🟢", "Spinach 🥬", "Coriander 🌿"],
    "September": ["Ridge Gourd 🎋", "Cucumber 🥒", "Spinach 🥬"],
    "October": ["Fenugreek 🌿", "Spinach 🥬", "Carrot 🥕"],
    "November": ["Tomato 🍅", "Brinjal 🍆", "Beans 🫘"],
    "December": ["Radish 🥕", "Fenugreek 🌿", "Coriander 🌿"]
    },
    "Rajasthan": {
    "January": ["Spinach 🥬", "Carrot 🥕", "Cabbage 🥬"],
    "February": ["Radish 🥕", "Spinach 🥬", "Coriander 🌿"],
    "March": ["Tomato 🍅", "Chillies 🌶️", "Mint 🌱"],
    "April": ["Brinjal 🍆", "Cucumber 🥒", "Mint 🌱"],
    "May": ["Pumpkin 🎃", "Okra 🟢", "Spinach 🥬"],
    "June": ["Bottle Gourd 🥒", "Amaranth 🌿", "Chillies 🌶️"],
    "July": ["Cucumber 🥒", "Beans 🫘", "Pumpkin 🎃"],
    "August": ["Okra 🟢", "Spinach 🥬", "Coriander 🌿"],
    "September": ["Ridge Gourd 🎋", "Cucumber 🥒", "Spinach 🥬"],
    "October": ["Fenugreek 🌿", "Spinach 🥬", "Carrot 🥕"],
    "November": ["Tomato 🍅", "Brinjal 🍆", "Beans 🫘"],
    "December": ["Radish 🥕", "Fenugreek 🌿", "Coriander 🌿"]
},

}

def seasonal_crop_suggestions(location, month):
    crops = crop_calendar.get(location, {}).get(month, [])
    if not crops:
        return f"No crop data available for {location} in {month}."
    crop_list = ", ".join(crops)
    return f"Recommended crops for {location} in {month}:\n{crop_list}"

def suggest_terrace_plants(area):
    if area is None:
        return ""
    if area < 20:
        return "Perfect for herbs like mint, coriander, and leafy greens like spinach or amaranth."
    elif area < 50:
        return "You can grow tomatoes, chillies, brinjal, and compact vegetables in grow bags or containers."
    elif area < 150:
        return "Try root crops like carrots, radish, and climbers like beans or ridge gourd with trellises."
    else:
        return "You have space for raised beds, fruiting plants like papaya or guava, and even vertical gardens."

def suggest_garden_plants(area):
    if area is None:
        return ""
    if area < 20:
        return "Grow leafy greens, spinach, or small herbs in patches or borders."
    elif area < 50:
        return "Try compact vegetables like okra, chillies, and bush beans."
    elif area < 150:
        return "You can grow root crops, gourds, and seasonal vegetables like pumpkin or cucumber."
    else:
        return "Great space for fruit trees, climbers, and multi-layered planting like banana + turmeric + greens."

# 🩺 Load trained PyTorch model (Healthy vs Stressed)
class PlantHealthModel(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.model = torch.hub.load('pytorch/vision:v0.10.0', 'resnet18', pretrained=False)
        self.model.fc = torch.nn.Linear(self.model.fc.in_features, 2)

    def forward(self, x):
        return self.model(x)

model = models.resnet18(weights=None)
model.fc = torch.nn.Linear(model.fc.in_features, 2)
model.load_state_dict(torch.load("plant_diagnosis_model.pth", map_location=torch.device('cpu')))
model.eval()

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])

def is_plant_image(image_path):
    try:
        image = Image.open(image_path).convert("RGB")
        input_tensor = transform(image).unsqueeze(0)
        with torch.no_grad():
            output = model(input_tensor)
            probs = torch.softmax(output, dim=1)
            confidence, predicted = torch.max(probs, 1)
        return confidence.item() > 0.5
    except Exception:
        return False

# 🩺 Plant diagnosis function
def diagnose_plant(image_path):
    try:
        image = Image.open(image_path).convert("RGB")
        input_tensor = transform(image).unsqueeze(0)
        with torch.no_grad():
            output = model(input_tensor)
            probs = torch.softmax(output, dim=1)
            confidence, predicted = torch.max(probs, 1)

        # Gatekeeping: Only allow if confidence is strong
        if confidence.item() < 0.5:
            return "⚠️ This doesn’t look like a plant photo. Please upload a clear image of a leaf or plant."

        if predicted.item() == 0:
            return (
                f"🟢 Condition: Healthy\n"
                f"✅ Diagnosis: No visible issues\n"
                f"🌿 Care Tips: Maintain regular watering and sunlight\n"
                f"Confidence: {confidence.item():.2%}"
            )
        else:
            return (
                f"🟡 Condition: Stressed\n"
                f"🔍 Diagnosis: Signs of stress detected\n"
                f"🌿 Care Tips: Check for pests, adjust watering, and ensure proper sunlight\n"
                f"Confidence: {confidence.item():.2%}"
            )
    except Exception as e:
        return f"⚠️ Error: Could not process image.\nDetails: {str(e)}"



# 🌿 Area-based plant suggestions
def suggest_terrace_plants(area):
    if area is None:
        return ""
    if area < 20:
        return "Perfect for herbs like mint, coriander, and leafy greens like spinach or amaranth."
    elif area < 50:
        return "You can grow tomatoes, chillies, brinjal, and compact vegetables in grow bags or containers."
    elif area < 150:
        return "Try root crops like carrots, radish, and climbers like beans or ridge gourd with trellises."
    else:
        return "You have space for raised beds, fruiting plants like papaya or guava, and even vertical gardens."

def suggest_garden_plants(area):
    if area is None:
        return ""
    if area < 20:
        return "Grow leafy greens, spinach, or small herbs in patches or borders."
    elif area < 50:
        return "Try compact vegetables like okra, chillies, and bush beans."
    elif area < 150:
        return "You can grow root crops, gourds, and seasonal vegetables like pumpkin or cucumber."
    else:
        return "Great space for fruit trees, climbers, and multi-layered planting like banana + turmeric + greens."



def seasonal_crop_suggestions(location, month):
    month = month.strip().capitalize()
    crops = crop_calendar.get(location, {}).get(month, [])
    if not crops:
        return f"No crop data available for {location} in {month}."
    crop_list = ", ".join(crops)
    return f"🌾 Recommended crops for {location} in {month}:\n{crop_list}"

# 💬 Chat wrapper
def chatbot_wrapper(message, history):
    return homelyharvest_chatbot(message, history)

# 🌼 Build Gradio app
with gr.Blocks(title=brand_info["organizationName"]) as app:

    # Custom CSS
    gr.HTML(f"""
    <style>
        body {{
            background-color: #ccffcc;
            font-family: 'Segoe UI', sans-serif;
        }}
        .gradio-container {{
            background-color: #ccffcc;
            border: 2px solid {secondary_color};
            border-radius: 12px;
            padding: 10px;
        }}
        h1, label, .markdown-text {{
            color: #2E4F2E;
        }}
        button {{
            background-color: {primary_color} !important;
            color: white !important;
            border-radius: 8px !important;
        }}
        .chatbot .message.assistant {{
            background-color: #e6ffe6 !important;
            border-radius: 10px !important;
        }}
    </style>
    """)

    # Header
    gr.HTML(f"""
        <div style="text-align:center; margin-bottom:20px;">
            <h1 style="color:{primary_color}; font-size:36px; font-weight:bold;">HOMELY HARVEST</h1>
        </div>
    """)

    # Greeting
    gr.Markdown(f"{brand_info['chatbot']['greeting']}")

    # 🌿 Area-based suggestions
    with gr.Row():
        with gr.Column():
            terrace_input = gr.Number(label="Terrace area (sq ft)", interactive=True)
            terrace_output = gr.Textbox(label="Terrace plant suggestions", interactive=False)
        with gr.Column():
            garden_input = gr.Number(label="Garden area (sq ft)", interactive=True)
            garden_output = gr.Textbox(label="Garden plant suggestions", interactive=False)

    terrace_input.change(fn=suggest_terrace_plants, inputs=terrace_input, outputs=terrace_output)
    garden_input.change(fn=suggest_garden_plants, inputs=garden_input, outputs=garden_output)

    # 📅 Seasonal Crop Calendar
    with gr.Row():
        location_dropdown = gr.Dropdown(label="Select your location", choices=list(crop_calendar.keys()), value="Tamil Nadu")
        month_dropdown = gr.Dropdown(label="Choose a month", choices=[
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December"
        ], value=datetime.datetime.now().strftime("%B"))
    crop_output = gr.Textbox(label="Seasonal crop suggestions", interactive=False)

    location_dropdown.change(fn=seasonal_crop_suggestions, inputs=[location_dropdown, month_dropdown], outputs=crop_output)
    month_dropdown.change(fn=seasonal_crop_suggestions, inputs=[location_dropdown, month_dropdown], outputs=crop_output)

    # 💬 Chat interface
    gr.ChatInterface(
        fn=chatbot_wrapper,
        type="messages",
        title=brand_info["slogan"],
        examples=[
            ["How do I make my garden more eco-friendly?"],
            ["I'm curious about starting a garden—what should I know first?"],
            ["Is September a good time to plant tomatoes in Tamil Nadu?"],
            ["Can you help me plan a small organic garden with seasonal crops?"]
        ],
        chatbot=gr.Chatbot(type="messages")
    )

    # 🩺 Plant Doctor
    gr.Markdown("### 🩺 Plant Doctor: Upload a photo to check your plant's health")
    with gr.Row():
        plant_image = gr.Image(type="filepath", label="Upload a photo of your plant")
        diagnosis_output = gr.Textbox(label="Plant Health Report", interactive=False, lines=8)
    plant_image.change(fn=diagnose_plant, inputs=plant_image, outputs=diagnosis_output)

    # Footer
    gr.HTML(f"""
        <div style="text-align:center; margin-top:30px; color:{secondary_color}; font-size:14px;">
            © {brand_info['organizationName']} · Contact: 
            <a href="mailto:{brand_info["email"]}" style="color:{primary_color}; text-decoration:none;">
                {brand_info["email"]}
            </a>
        </div>
    """)

# 🚀 Launch
if __name__ == "__main__":
    app.launch()