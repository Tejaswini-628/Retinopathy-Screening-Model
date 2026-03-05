import torch
from model.model_arch import APTOS_Ensemble

# Device
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Create model
model = APTOS_Ensemble(num_classes=5)

# Load trained weights
model.load_state_dict(
    torch.load("model/best_model.pth", map_location=device)
)

model.to(device)
model.eval()

print("✅ Ensemble model loaded successfully on", device)
