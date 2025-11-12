import os
import torch
from diffusers import StableDiffusionPipeline, EulerAncestralDiscreteScheduler
from PIL import Image
import random

class ImageGenerator:
    """Simple wrapper to load Stable Diffusion pipeline lazily and generate images."""
    def __init__(self, model_id: str = "runwayml/stable-diffusion-v1-5"):
        self.model_id = model_id
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.pipe = None

    def _load_pipe(self):
        if self.pipe is None:
            # Charger le scheduler si vous voulez remplacer le scheduler par défaut
            scheduler = EulerAncestralDiscreteScheduler.from_pretrained(self.model_id, subfolder="scheduler")
            # Charger la pipeline (attention: nécessite accès Hugging Face et beaucoup de RAM GPU)
            self.pipe = StableDiffusionPipeline.from_pretrained(
                self.model_id,
                scheduler=scheduler,
                torch_dtype=torch.float16 if self.device=="cuda" else torch.float32,
            )
            self.pipe = self.pipe.to(self.device)

    def generate(self, prompt: str, num_inference_steps: int = 50, guidance_scale: float = 7.5, seed: int | None = None) -> Image.Image:
        """Génère une image depuis un prompt. Retourne un objet PIL.Image."""
        self._load_pipe()
        if seed is None:
            seed = random.randint(0, 2**32 - 1)
        generator = torch.Generator(device=self.device).manual_seed(int(seed)) if self.device=="cuda" else torch.Generator().manual_seed(int(seed))
        output = self.pipe(prompt, num_inference_steps=int(num_inference_steps), guidance_scale=float(guidance_scale), generator=generator)
        img = output.images[0]
        return img
