# ComfyUI YuE2 Style Picker

A custom node for ComfyUI that makes choosing music styles, instruments and genres for YuE2 quick and easy. Browse presets, select a mood, and edit the final style prompt directly in your workflow.

## Features

- 455 music style presets, plus a custom option.
- Searchable visual style library with genres and country-specific styles.
- Solo instruments, instrument combinations, orchestral music, soundtracks, and more.
- Mood selection and custom tags.
- Editable style prompt with live preview.
- No additional Python dependencies or model downloads.

## Requirements
install this node for converting vocals into instruments. check the workflow in this repo.
https://github.com/rmatif/ComfyUI-YuE2-Instrumental

## Installation

Open a terminal in your `ComfyUI/custom_nodes` folder and run:

```bash
git clone https://github.com/Dead-Pianist/YuE2-Style-Picker.git
```

Alternatively, download the repository as a ZIP and extract it into `ComfyUI/custom_nodes`. Make sure the extension folder contains `__init__.py`.

Restart ComfyUI and refresh your browser.

## Usage or just use my workflow

1. Double-click the ComfyUI canvas and search for **YuE2 Style Picker**.
2. Click **Browse style library** and select a preset.
3. Optionally choose a mood or add custom tags.
4. Edit the final style prompt if needed.
5. Connect the **style** output to the **style** input of your YuE2 node.

```text
YuE2 Style Picker (style) → YuE2 Generate Music (style)
```

You can also connect it to **YuE2 Generate ABC**. If the style field is a widget, convert it to an input first, if necessary.

Changing a preset, mood or custom tags rebuilds the prompt, so make manual edits last.

## Note

This node generates a style prompt, not music. It requires a separate music-generation workflow and does not guarantee that YuE2 will follow every instrument or vocal instruction.
