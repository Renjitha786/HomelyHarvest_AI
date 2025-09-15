import torch
import torchvision.transforms as transforms
import torchvision.datasets as datasets
import torchvision.models as models
from torch import nn, optim
import os

# 📁 Paths
data_dir = "E:/homelyharvest_ai/dataset"
save_path = "E:/homelyharvest_ai/plant_diagnosis_model.pth"

# ✅ Check dataset path
if not os.path.exists(data_dir):
    raise FileNotFoundError(f"❌ Dataset folder not found at: {data_dir}")

# 🌿 Transform pipeline
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])

# 📦 Load dataset
dataset = datasets.ImageFolder(root=data_dir, transform=transform)
print(f"✅ Loaded {len(dataset)} images across {len(dataset.classes)} classes: {dataset.classes}")

if len(dataset) == 0:
    raise ValueError("❌ No images found in dataset. Please check folder structure and image formats.")

loader = torch.utils.data.DataLoader(dataset, batch_size=8, shuffle=True)

# 🧠 Define model
model = models.resnet18(weights=models.ResNet18_Weights.DEFAULT)
model.fc = nn.Linear(model.fc.in_features, 2)  # Binary classifier: Healthy vs Stressed

# ⚙️ Training setup
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

# 🚀 Train loop
print("🚀 Starting training...")
for epoch in range(5):  # You can increase this for better accuracy
    running_loss = 0.0
    for images, labels in loader:
        print("🔄 Processing batch...")
        outputs = model(images)
        loss = criterion(outputs, labels)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        running_loss += loss.item()
    print(f"📊 Epoch [{epoch+1}/5], Loss: {running_loss:.4f}")

# 💾 Save model
torch.save(model.state_dict(), save_path)
print(f"✅ Model saved to {save_path}")
