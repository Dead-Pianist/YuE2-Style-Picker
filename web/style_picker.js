import { app } from "../../scripts/app.js";
import { PRESETS, MOODS, AUTO_PROMPT } from "./style_presets.js";
import { openPresetBrowser } from "./preset_browser.js";

const installed = new WeakSet();
const controlNames = ["preset", "mood", "additional_tags"];
const widget = (node, name) => node.widgets?.find(w => w.name === name);

function composePrompt(node, overrideName, overrideValue) {
    const get = (name, fallback) => name === overrideName && overrideValue !== undefined
        ? overrideValue : (widget(node, name)?.value ?? fallback);
    const preset = get("preset", "Piano + Percussion");
    const mood = get("mood", "Preset default");
    const parts = [
        PRESETS[preset] ?? "",
        MOODS[mood] ?? "",
        String(get("additional_tags", "")),
    ];
    return parts.map(p => p.replace(/^[ ,\n\t]+|[ ,\n\t]+$/g, "")).filter(Boolean).join(", ");
}

function updatePreview(node, overrideName, overrideValue) {
    const preview = widget(node, "style_prompt");
    if (!preview) return;
    const output = composePrompt(node, overrideName, overrideValue);
    preview.value = output;
    // The native multiline STRING widget owns serialization and editing.
    // Update the DOM as well for frontends with a separate text input.
    if (preview.inputEl && preview.inputEl.value !== output) preview.inputEl.value = output;
    node.setDirtyCanvas?.(true, true);
}

function attach(node) {
    if (installed.has(node) || !widget(node, "style_prompt")) return;
    installed.add(node);
    for (const name of controlNames) {
        const control = widget(node, name);
        if (!control) continue;
        const original = control.callback;
        control.callback = function(value, ...args) {
            const result = original?.call(this, value, ...args);
            updatePreview(node, name, value);
            return result;
        };
        if (name === "additional_tags" && control.inputEl?.addEventListener) {
            control.inputEl.addEventListener("input", () => updatePreview(node, name, control.inputEl.value));
        }
    }
    node.addWidget?.("button", "🎵 Browse style library", null, () => {
        const preset = widget(node, "preset");
        if (!preset) return;
        openPresetBrowser(preset.value, name => {
            preset.value = name;
            updatePreview(node, "preset", name);
        }, name => composePrompt(node, "preset", name));
    }, { serialize: false });
    node.addWidget?.("button", "Reset prompt from preset", null, () => updatePreview(node), { serialize: false });
    if (widget(node, "style_prompt").value === AUTO_PROMPT || widget(node, "style_prompt").value == null) {
        updatePreview(node);
    }
}

app.registerExtension({
    name: "YuE2.StylePicker.EditablePrompt",
    async beforeRegisterNodeDef(nodeType, nodeData) {
        if (nodeData.name !== "YuE2StylePicker") return;
        const originalCreated = nodeType.prototype.onNodeCreated;
        nodeType.prototype.onNodeCreated = function(...args) {
            const result = originalCreated?.apply(this, args);
            attach(this);
            return result;
        };
        const originalConfigure = nodeType.prototype.onConfigure;
        nodeType.prototype.onConfigure = function(info, ...args) {
            const result = originalConfigure?.call(this, info, ...args);
            attach(this);
            const saved = info?.widgets_values;
            // v1.0: [preset, mood, instrumental_only, additional_tags].
            // Remove the old toggle and restore the extra tags to the right widget.
            if (Array.isArray(saved) && typeof saved[2] === "boolean") {
                const tags = widget(this, "additional_tags");
                if (tags) tags.value = typeof saved[3] === "string" ? saved[3] : "";
                const preview = widget(this, "style_prompt");
                if (preview && typeof saved[4] === "string" && saved[4] !== AUTO_PROMPT) {
                    preview.value = saved[4];
                } else {
                    updatePreview(this);
                }
            } else if ((Array.isArray(saved) && saved.length < 4)
                || widget(this, "style_prompt")?.value === AUTO_PROMPT) {
                updatePreview(this);
            }
            return result;
        };
    },
    nodeCreated(node) {
        if (node.comfyClass === "YuE2StylePicker") attach(node);
    }
});
