from dataclasses import dataclass

@dataclass
class Config:
  input_dim: int = 64
  latent_dim: int = 8
  hidden_dims: list = (128, 64, 32)
  activation: str = "sigmoid"
  threshold_percentile: float = 99.0
  learning_rate: float = 1e-3
  epochs: int = 50
  batch_size: int = 256
  model_path: str = "artificats/autoencoder.pt"
  threshold_path: str = "artifacts/threshold.json"

config = Config()
