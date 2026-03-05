import torch
import torch.nn as nn
import timm


class APTOS_Ensemble(nn.Module):
    def __init__(self, num_classes=5):
        super(APTOS_Ensemble, self).__init__()

        # Backbone models (same as training)
        self.densenet = timm.create_model(
            "densenet121", pretrained=False, num_classes=0, global_pool='avg'
        )

        self.efficientformer = timm.create_model(
            "efficientformer_l1", pretrained=False, num_classes=0, global_pool='avg'
        )

        self.convnext = timm.create_model(
            "convnext_tiny", pretrained=False, num_classes=0, global_pool='avg'
        )

        # Feature dimension (concatenation)
        self.feature_dim = (
            self.densenet.num_features +
            self.efficientformer.num_features +
            self.convnext.num_features
        )

        # Final classifier (same as training)
        self.classifier = nn.Sequential(
            nn.Linear(self.feature_dim, 512),
            nn.ReLU(),
            nn.Dropout(0.4),
            nn.Linear(512, num_classes)
        )

    def forward(self, x):
        d_out = self.densenet(x)
        e_out = self.efficientformer(x)
        c_out = self.convnext(x)

        combined = torch.cat([d_out, e_out, c_out], dim=1)
        return self.classifier(combined)
