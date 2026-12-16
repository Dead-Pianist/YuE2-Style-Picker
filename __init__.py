"""A dependency-free style prompt picker for YuE2 and other music models."""
from .presets import PRESETS, MOODS

WEB_DIRECTORY = "./web"
AUTO_PROMPT = "__YUE2_AUTO_STYLE_PROMPT__"
__version__ = "1.4.0"

class YuE2StylePicker:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "preset": (list(PRESETS), {"default": "Piano + Percussion"}),
                "mood": (list(MOODS), {"default": "Preset default"}),
                "additional_tags": ("STRING", {"default": "", "multiline": True, "dynamicPrompts": False}),
            },
            "optional": {
                "style_prompt": ("STRING", {"default": AUTO_PROMPT, "multiline": True, "dynamicPrompts": False, "tooltip": "Editable final prompt sent to the music model. Changing the preset, mood, or additional tags rebuilds it."}),
            },
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("style",)
    FUNCTION = "build_style"
    CATEGORY = "audio/YuE2"
    DESCRIPTION = "Choose an instrument arrangement or musical genre and output a style prompt. This conditions the model; it does not forcibly remove vocals or other instruments."

    def build_style(self, preset, mood, additional_tags, style_prompt=None):
        if style_prompt is not None and style_prompt != AUTO_PROMPT:
            return (style_prompt,)
        if preset not in PRESETS:
            raise ValueError(f"Unknown style preset: {preset}")
        if mood not in MOODS:
            raise ValueError(f"Unknown mood: {mood}")
        parts = [PRESETS[preset], MOODS[mood], additional_tags.strip()]
        prompt = ", ".join(p.strip(" ,\n\t") for p in parts if p.strip(" ,\n\t"))
        return (prompt,)

NODE_CLASS_MAPPINGS = {"YuE2StylePicker": YuE2StylePicker}
NODE_DISPLAY_NAME_MAPPINGS = {"YuE2StylePicker": "YuE2 Style Picker"}
