import torch
from huggingface_hub import hf_hub_download

class WaterDetectionModel:
    def __init__(self, repo_id: str, filename="model.pt"):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"Using device: {self.device}")

        model_path = hf_hub_download(repo_id=repo_id, filename=filename)
        self.model = torch.load(model_path, map_location=self.device)
        self.model.eval()

    @torch.no_grad()
    def predict(self, batch):
        return self.model(batch.to(self.device))
