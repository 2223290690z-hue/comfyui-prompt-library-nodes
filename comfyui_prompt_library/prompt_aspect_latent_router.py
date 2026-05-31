import re
import torch


class PromptAspectLatentRouter:
    """
    ComfyUI custom node.
    Reads aspect tags from prompt, creates matching empty latent, and removes the control tag from prompt.

    Supported tags:
      [story]     -> 768 x 1344
      [portrait]  -> 832 x 1216
      [square]    -> 1024 x 1024
      [banner]    -> 1536 x 640
      [landscape] -> 1216 x 832
      [iPhone 12 mini] -> 768 x 1664
    """

    ASPECTS = {
        "story": (768, 1344),
        "portrait": (832, 1216),
        "square": (1024, 1024),
        "banner": (1536, 640),
        "landscape": (1216, 832),
        "iPhone 12 mini": (768, 1664),
    }

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "string": ("STRING", {"multiline": True, "default": ""}),
                "default_aspect": (list(cls.ASPECTS.keys()), {"default": "landscape"}),
                "batch_size": ("INT", {"default": 1, "min": 1, "max": 64}),
            }
        }

    RETURN_TYPES = ("LATENT", "STRING")
    RETURN_NAMES = ("LATENT", "STRING")
    FUNCTION = "route"
    CATEGORY = "utils/prompt"

    def route(self, string, default_aspect="landscape", batch_size=1):
        pattern = r"\[(story|portrait|square|banner|landscape)\]"
        matches = re.findall(pattern, string or "", flags=re.IGNORECASE)

        # Priority rule: use the first aspect tag found in the prompt.
        aspect = matches[0].lower() if matches else default_aspect
        width, height = self.ASPECTS.get(aspect, self.ASPECTS[default_aspect])

        cleaned = re.sub(pattern, "", string or "", flags=re.IGNORECASE)
        cleaned = re.sub(r"\s*,\s*,+", ",", cleaned)
        cleaned = re.sub(r"[ \t]+\n", "\n", cleaned).strip()

        latent = torch.zeros([batch_size, 4, height // 8, width // 8])
        return ({"samples": latent}, cleaned)


NODE_CLASS_MAPPINGS = {
    "PromptAspectLatentRouter": PromptAspectLatentRouter,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "PromptAspectLatentRouter": "Prompt Aspect Latent Router",
}
