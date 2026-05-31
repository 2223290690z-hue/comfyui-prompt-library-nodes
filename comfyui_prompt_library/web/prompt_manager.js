import { app } from "../../scripts/app.js";

const SELECT_ITEM_LABEL = "(select item to add)";
const SELECT_REMOVE_LABEL = "(select term to remove)";
const SELECT_LABELS = new Set([
  SELECT_ITEM_LABEL,
  "(add appearance)",
  "(add pose)",
  "(add scene)",
  "(add camera)",
  "(add prop)",
  "(add clothing)",
  "(add lighting)",
]);

const PRESET_REMOVE_EXCLUDE_TERMS = new Set([
  "masterpiece",
  "best quality",
  "high detail",
  "clean composition",
  "detailed background",
  "natural lighting",
  "sharp focus",
  "realistic texture",
  "concept art",
  "cinematic lighting",
  "cohesive color palette",
]);

function getWidget(node, name) {
  return node.widgets?.find((widget) => widget.name === name);
}

function pickerValueToAddition(value) {
  if (!value || SELECT_LABELS.has(value)) {
    return "";
  }

  const match = String(value).match(/^([^:]+):\s*(.+)$/);
  if (!match) {
    return "";
  }

  const category = match[1].trim();
  const title = match[2].trim();
  return `${category}: ${title}`;
}

function appendLine(widget, line) {
  if (!widget || !line) {
    return;
  }

  const current = String(widget.value || "").trim();
  const lines = current
    ? current.split(/\r?\n/).map((item) => item.trim()).filter(Boolean)
    : [];

  if (!lines.includes(line)) {
    lines.push(line);
  }

  widget.value = lines.join("\n");
  widget.callback?.(widget.value);
}

function setWidgetValue(widget, value) {
  if (!widget) {
    return;
  }
  widget.value = value || "";
  widget.callback?.(widget.value);
}

function widgetValue(node, name, fallback = "") {
  const widget = getWidget(node, name);
  return widget?.value ?? fallback;
}

function normalizeTermForRemove(value) {
  return String(value || "")
    .trim()
    .toLowerCase()
    .replace(/^,+|,+$/g, "")
    .replace(/^break$/i, "break")
    .replace(/^no\.\s*([123])\s*girls?$/i, "no.$1girl")
    .replace(/^\\?\(+|\\?\)+$/g, "")
    .replace(/:[0-9]+(?:\.[0-9]+)?$/g, "")
    .replace(/\\[()]/g, "")
    .replace(/\s+/g, " ")
    .trim();
}

function removableTermsFromPrompt(promptText) {
  const seen = new Set();
  const terms = [];
  const chunks = String(promptText || "")
    .replace(/\r?\n/g, ",")
    .split(",")
    .map((item) => item.trim())
    .filter(Boolean);

  for (const chunk of chunks) {
    const normalized = normalizeTermForRemove(chunk);
    if (!normalized || PRESET_REMOVE_EXCLUDE_TERMS.has(normalized)) {
      continue;
    }
    if (normalized.length < 2 || seen.has(normalized)) {
      continue;
    }
    seen.add(normalized);
    terms.push(chunk);
  }

  return terms.sort((a, b) => a.localeCompare(b));
}

function collectUnifiedInputs(node) {
  return {
    prefix: widgetValue(node, "prefix", "illustration quality"),
    role_1: widgetValue(node, "role_1", ""),
    outfit_1: widgetValue(node, "outfit_1", "(first outfit)"),
    role_2: widgetValue(node, "role_2", "(none)"),
    outfit_2: widgetValue(node, "outfit_2", "(first outfit)"),
    role_3: widgetValue(node, "role_3", "(none)"),
    outfit_3: widgetValue(node, "outfit_3", "(first outfit)"),
    additions: widgetValue(node, "additions", ""),
    manual_prompt: widgetValue(node, "manual_prompt", ""),
    seed: widgetValue(node, "seed", 0),
  };
}

function debounce(fn, wait = 180) {
  let timer = null;
  return (...args) => {
    clearTimeout(timer);
    timer = setTimeout(() => fn(...args), wait);
  };
}

async function refreshUnifiedPreview(node) {
  const selected = getWidget(node, "selected_terms_preview");
  const prompt = getWidget(node, "prompt_preview");
  if (!selected || !prompt) {
    return;
  }

  try {
    const response = await fetch("/prompt_manager/preview", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(collectUnifiedInputs(node)),
    });
    if (!response.ok) {
      throw new Error(`Preview request failed: ${response.status}`);
    }
    const data = await response.json();
    setWidgetValue(selected, data.selected || "");
    setWidgetValue(
      prompt,
      [
        "[positive]",
        data.positive || "",
        "",
        "[library]",
        data.library_path || "",
      ].join("\n")
    );
    updateRemoveTermPicker(node, data.positive || "");
    node.setDirtyCanvas?.(true, true);
  } catch (error) {
    setWidgetValue(prompt, `Preview error: ${error.message}`);
  }
}

function updateRemoveTermPicker(node, positivePrompt) {
  const picker = getWidget(node, "remove_term_picker");
  if (!picker) {
    return;
  }
  const current = picker.value;
  const values = [SELECT_REMOVE_LABEL, ...removableTermsFromPrompt(positivePrompt)];
  picker.options = picker.options || {};
  picker.options.values = values;
  if (!values.includes(current)) {
    picker.value = SELECT_REMOVE_LABEL;
  }
}

function hookPreviewRefresh(node) {
  const update = debounce(() => refreshUnifiedPreview(node));
  const names = [
    "prefix",
    "role_1",
    "outfit_1",
    "role_2",
    "outfit_2",
    "role_3",
    "outfit_3",
    "additions",
    "manual_prompt",
    "seed",
  ];

  for (const name of names) {
    const widget = getWidget(node, name);
    if (!widget || widget.__promptManagerPreviewHooked) {
      continue;
    }
    widget.__promptManagerPreviewHooked = true;
    const originalCallback = widget.callback;
    widget.callback = (value, ...args) => {
      originalCallback?.call(widget, value, ...args);
      update();
    };
  }

  for (const name of ["selected_terms_preview", "prompt_preview"]) {
    const widget = getWidget(node, name);
    if (widget?.inputEl) {
      widget.inputEl.readOnly = true;
    }
  }

  update();
}

function roleTitle(value) {
  if (!value || value.startsWith("(")) {
    return "";
  }
  return String(value).split(" | ").pop().trim();
}

function reorderOutfitsForRole(roleWidget, outfitWidget) {
  const values = outfitWidget?.options?.values;
  if (!roleWidget || !outfitWidget || !Array.isArray(values)) {
    return;
  }

  const title = roleTitle(roleWidget.value);
  if (!title) {
    return;
  }

  const fixed = values.filter((value) => value === "(none)" || value === "(first outfit)");
  const own = values.filter((value) => String(value).startsWith(`${title} / `));
  const other = values.filter((value) => !fixed.includes(value) && !own.includes(value));
  outfitWidget.options.values = [...fixed, ...own, ...other];
}

function hookPicker(node, pickerName, resetValue) {
  const picker = getWidget(node, pickerName);
  const additions = getWidget(node, "additions");

  if (!picker || !additions || picker.__promptManagerAppendHooked) {
    return;
  }

  picker.__promptManagerAppendHooked = true;
  const originalCallback = picker.callback;

  picker.callback = (value, ...args) => {
    originalCallback?.call(picker, value, ...args);

    if (picker.__promptManagerSuppressAppend) {
      return;
    }

    const line = pickerValueToAddition(value);
    if (!line) {
      return;
    }

    appendLine(additions, line);

    picker.__promptManagerSuppressAppend = true;
    picker.value = resetValue;
    picker.__promptManagerSuppressAppend = false;
    refreshUnifiedPreview(node);
    node.setDirtyCanvas?.(true, true);
  };
}

function hookRemoveTermPicker(node) {
  if (node.__promptManagerRemovePickerHooked) {
    return;
  }
  node.__promptManagerRemovePickerHooked = true;

  const picker = node.addWidget(
    "combo",
    "remove_term_picker",
    SELECT_REMOVE_LABEL,
    (value) => {
      if (!value || value === SELECT_REMOVE_LABEL || picker.__promptManagerSuppressRemove) {
        return;
      }
      const additions = getWidget(node, "additions");
      appendLine(additions, `- ${value}`);
      picker.__promptManagerSuppressRemove = true;
      picker.value = SELECT_REMOVE_LABEL;
      picker.__promptManagerSuppressRemove = false;
      refreshUnifiedPreview(node);
      node.setDirtyCanvas?.(true, true);
    },
    { values: [SELECT_REMOVE_LABEL] }
  );
}

function hookLoRASwitchboard(node) {
  if (node.__promptManagerLoRAHooked) {
    return;
  }
  node.__promptManagerLoRAHooked = true;

  node.addWidget("button", "Enable Next LoRA Slot", null, () => {
    for (let index = 1; index <= 12; index += 1) {
      const enabled = getWidget(node, `lora_${index}_enabled`);
      if (!enabled) {
        continue;
      }
      if (!enabled.value) {
        setWidgetValue(enabled, true);
        node.setDirtyCanvas?.(true, true);
        return;
      }
    }
  });
}

app.registerExtension({
  name: "comfyuitool.promptManager",
  beforeRegisterNodeDef(nodeType, nodeData) {
    if (!nodeData?.name?.startsWith("PromptManager")) {
      return;
    }

    const onNodeCreated = nodeType.prototype.onNodeCreated;
    nodeType.prototype.onNodeCreated = function () {
      const result = onNodeCreated?.apply(this, arguments);
      if (nodeData.name === "PromptManagerUnifiedT2ISource" || nodeData.name === "PromptManagerUnifiedT2ISourceV2") {
        hookRemoveTermPicker(this);
        hookPicker(this, "picker_appearance", "(add appearance)");
        hookPicker(this, "picker_pose", "(add pose)");
        hookPicker(this, "picker_scene", "(add scene)");
        hookPicker(this, "picker_camera", "(add camera)");
        hookPicker(this, "picker_prop", "(add prop)");
        hookPicker(this, "picker_clothing", "(add clothing)");
        hookPicker(this, "picker_lighting", "(add lighting)");

        const role1 = getWidget(this, "role_1");
        const role2 = getWidget(this, "role_2");
        const role3 = getWidget(this, "role_3");
        const outfit1 = getWidget(this, "outfit_1");
        const outfit2 = getWidget(this, "outfit_2");
        const outfit3 = getWidget(this, "outfit_3");

        const hookRole = (roleWidget, outfitWidget) => {
          if (!roleWidget || roleWidget.__promptManagerOutfitHooked) {
            return;
          }

          roleWidget.__promptManagerOutfitHooked = true;
          const originalCallback = roleWidget.callback;
          roleWidget.callback = (value, ...args) => {
            originalCallback?.call(roleWidget, value, ...args);
            reorderOutfitsForRole(roleWidget, outfitWidget);
            refreshUnifiedPreview(this);
          };
          reorderOutfitsForRole(roleWidget, outfitWidget);
        };

        hookRole(role1, outfit1);
        hookRole(role2, outfit2);
        hookRole(role3, outfit3);
        hookPreviewRefresh(this);
      }

      if (nodeData.name === "PromptManagerLoRASwitchboard") {
        hookLoRASwitchboard(this);
      }
      return result;
    };
  },
});
