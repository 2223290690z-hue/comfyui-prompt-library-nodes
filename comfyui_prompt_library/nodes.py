import json
import random
import re
from pathlib import Path, PurePath

try:
    import folder_paths
except Exception:
    folder_paths = None

try:
    import comfy.sd
    import comfy.utils
except Exception:
    comfy = None


DEFAULT_LIBRARY_PATH = Path(__file__).resolve().parents[1] / "examples" / "sample-library.json"
EXPORT_DIR = Path(__file__).resolve().parents[1] / "exports"

ROLE_FOLDER = "\u89d2\u8272"
OUTFIT_FOLDER = "\u670d\u88c5"
OUTFIT_SET_FOLDER = "\u5957\u88c5\u5206\u7c7b"
APPEARANCE_FOLDER = "\u5916\u89c2"
POSE_FOLDER = "\u52a8\u4f5c\u59ff\u52bf"
SCENE_FOLDER = "\u73af\u5883\u573a\u666f"
CAMERA_FOLDER = "\u89c6\u89d2\u955c\u5934"
PROP_FOLDER = "\u9053\u5177\u7269\u4ef6"
LIGHTING_FOLDER = "\u6253\u5149"
NEGATIVE_FOLDERS = {"\u8d1f\u9762\u8bcd", "\u8d1f\u9762", "negative", "Negative"}
RAW_ADDITION_ALIASES = {"manual", "raw", "\u624b\u5199", "\u624b\u52a8", "\u539f\u6587"}

FOLDER_ALIASES = {
    "appearance": APPEARANCE_FOLDER,
    "appear": APPEARANCE_FOLDER,
    "\u5916\u89c2": APPEARANCE_FOLDER,
    "\u8868\u60c5": APPEARANCE_FOLDER,
    "pose": POSE_FOLDER,
    "\u52a8\u4f5c": POSE_FOLDER,
    "\u59ff\u52bf": POSE_FOLDER,
    "scene": SCENE_FOLDER,
    "environment": SCENE_FOLDER,
    "env": SCENE_FOLDER,
    "\u573a\u666f": SCENE_FOLDER,
    "\u73af\u5883": SCENE_FOLDER,
    "camera": CAMERA_FOLDER,
    "view": CAMERA_FOLDER,
    "\u955c\u5934": CAMERA_FOLDER,
    "\u89c6\u89d2": CAMERA_FOLDER,
    "\u673a\u4f4d": CAMERA_FOLDER,
    "prop": PROP_FOLDER,
    "props": PROP_FOLDER,
    "\u9053\u5177": PROP_FOLDER,
    "\u7269\u4ef6": PROP_FOLDER,
    "clothing": OUTFIT_FOLDER,
    "cloth": OUTFIT_FOLDER,
    "outfit": OUTFIT_FOLDER,
    "\u670d\u88c5": OUTFIT_FOLDER,
    "lighting": LIGHTING_FOLDER,
    "light": LIGHTING_FOLDER,
    "\u706f\u5149": LIGHTING_FOLDER,
    "\u6253\u5149": LIGHTING_FOLDER,
    "\u5149\u7167": LIGHTING_FOLDER,
}

NONE_LABEL = "(none)"
FIRST_OUTFIT_LABEL = "(first outfit)"
RANDOM_LABEL = "(random)"
SELECT_APPEARANCE_LABEL = "(add appearance)"
SELECT_POSE_LABEL = "(add pose)"
SELECT_SCENE_LABEL = "(add scene)"
SELECT_CAMERA_LABEL = "(add camera)"
SELECT_PROP_LABEL = "(add prop)"
SELECT_CLOTHING_LABEL = "(add clothing)"
SELECT_LIGHTING_LABEL = "(add lighting)"
LORA_NONE_LABEL = "(none)"
LORA_SLOT_COUNT = 12
WEB_DIRECTORY = "./comfyui_prompt_library/web"


def latest_library_path():
    if EXPORT_DIR.exists():
        exports = sorted(
            EXPORT_DIR.glob("prompts-backup-*.json"),
            key=lambda item: item.stat().st_mtime,
            reverse=True,
        )
        if exports:
            return exports[0]
    return Path(DEFAULT_LIBRARY_PATH)


def read_library():
    data = json.loads(latest_library_path().read_text(encoding="utf-8-sig"))
    return [item for item in data if isinstance(item, dict)]


def normalize_item(item):
    return {
        "id": item.get("id"),
        "title": str(item.get("title", "")).strip(),
        "content": str(item.get("content", "")).strip(),
        "folder": str(item.get("folder", "")).strip(),
        "pinned": bool(item.get("pinned", False)),
        "sourceType": str(item.get("sourceType", "")).strip(),
        "sourceRoleId": item.get("sourceRoleId"),
        "sourceOutfitName": str(item.get("sourceOutfitName", "")).strip(),
        "tags": [str(tag).strip() for tag in item.get("tags", []) if str(tag).strip()],
        "outfits": [
            {
                "name": str(outfit.get("name", "")).strip(),
                "content": str(outfit.get("content", "")).strip(),
                "pinned": bool(outfit.get("pinned", False)),
            }
            for outfit in item.get("outfits", [])
            if isinstance(outfit, dict)
        ],
    }


def library_items():
    return [normalize_item(item) for item in read_library()]


def split_terms(text):
    if not text:
        return []
    return [part.strip() for part in re.split(r"[\n,\uff0c;\uff1b;]+", str(text)) if part.strip()]


def format_to_comfyui(text):
    result = re.sub(r"[\u4e00-\u9fff]+", "", text or "")
    result = re.sub(r"[\u3000-\u303f\uff00-\uffef]", ",", result)
    result = re.sub(r"[\r\n]+", ",", result)
    result = re.sub(r",+", ",", result)
    result = re.sub(r"\s{2,}", " ", result)
    result = re.sub(r"^[,\s]+|[,\s]+$", "", result)

    seen = set()
    parts = []
    for part in [value.strip() for value in result.split(",") if value.strip()]:
        key = part.lower()
        if key not in seen:
            seen.add(key)
            parts.append(part)
    output = ", ".join(parts)
    return f"{output}," if output else ""


def prefix_text(prefix):
    presets = {
        "illustration quality": "masterpiece, best quality, clean composition, detailed background",
        "photo quality": "high detail, natural lighting, sharp focus, realistic texture",
        "concept art quality": "concept art, cinematic lighting, cohesive color palette",
        "quality only": "masterpiece, best quality, high detail",
        "none": "",
    }
    return presets.get(prefix, "")


def choice_query(choice):
    if not choice or choice == NONE_LABEL:
        return ""
    return str(choice).strip()


def choices_for_folder(folder, include_none=True, include_random=False):
    choices = []
    if include_none:
        choices.append(NONE_LABEL)
    if include_random:
        choices.append(RANDOM_LABEL)
    try:
        items = [item for item in library_items() if item["folder"] == folder]
    except Exception:
        return choices
    items.sort(key=lambda item: (not item["pinned"], item["title"].lower(), str(item.get("id", ""))))
    return choices + [item["title"] for item in items]


def split_outfit_label(label):
    if "/" not in str(label):
        return "", str(label).strip()
    role_title, outfit_name = [part.strip() for part in str(label).split("/", 1)]
    return role_title, outfit_name


def outfit_set_role_title(item):
    title = item.get("title", "")
    role_title, _ = split_outfit_label(title)
    if role_title:
        return role_title
    tags = item.get("tags", [])
    for tag in tags:
        if tag and tag != OUTFIT_SET_FOLDER:
            return tag
    return ""


def outfit_set_name(item):
    _, name = split_outfit_label(item.get("title", ""))
    return item.get("sourceOutfitName") or name


def outfit_set_entries():
    return [item for item in library_items() if item["folder"] == OUTFIT_SET_FOLDER and item["title"] and item["content"]]


def outfit_set_entries_for_role(role):
    role_id = str(role.get("id", ""))
    role_title = role.get("title", "").lower()
    matches = []
    for item in outfit_set_entries():
        source_role_id = str(item.get("sourceRoleId", ""))
        entry_role_title = outfit_set_role_title(item).lower()
        if (role_id and source_role_id == role_id) or (role_title and entry_role_title == role_title):
            matches.append(item)
    matches.sort(key=lambda item: (not item["pinned"], outfit_set_name(item).lower(), item["title"].lower()))
    return matches


def outfit_choices():
    choices = [NONE_LABEL, FIRST_OUTFIT_LABEL]
    try:
        labels = []
        seen = set()
        sort_keys = {}
        for item in library_items():
            if item["folder"] != ROLE_FOLDER:
                continue
            for outfit in item.get("outfits", []):
                if not outfit.get("name"):
                    continue
                label = f"{item['title']} / {outfit['name']}"
                if label not in seen:
                    seen.add(label)
                    labels.append(label)
                    sort_keys[label] = (not outfit.get("pinned", False), label.lower())
        for item in outfit_set_entries():
            label = item["title"]
            role_title, outfit_name = split_outfit_label(label)
            if not outfit_name:
                continue
            if label not in seen:
                seen.add(label)
                labels.append(label)
                sort_keys[label] = (not item.get("pinned", False), label.lower())
        labels.sort(key=lambda label: sort_keys.get(label, (True, label.lower())))
    except Exception:
        labels = []
    return choices + labels


def folder_alias(folder):
    aliases = {
        APPEARANCE_FOLDER: "appearance",
        POSE_FOLDER: "pose",
        SCENE_FOLDER: "scene",
        CAMERA_FOLDER: "camera",
        PROP_FOLDER: "prop",
        OUTFIT_FOLDER: "clothing",
        LIGHTING_FOLDER: "lighting",
    }
    return aliases.get(folder, "")


def addition_picker_choices(folder, label):
    choices = [label]
    try:
        items = [item for item in library_items() if item["folder"] == folder]
    except Exception:
        return choices
    items.sort(key=lambda item: (not item["pinned"], item["title"].lower(), str(item.get("id", ""))))
    alias = folder_alias(folder)
    return choices + [f"{alias}: {item['title']}" for item in items]


def lora_choices():
    choices = [LORA_NONE_LABEL]
    if folder_paths is None:
        return choices
    try:
        return choices + folder_paths.get_filename_list("loras")
    except Exception:
        return choices


def normalize_lora_tag_name(raw_name, name_mode):
    raw = str(raw_name or "").strip().replace("\\", "/")
    path = PurePath(raw)
    value = path.name if name_mode.startswith("basename") else raw

    if name_mode.endswith("no_ext"):
        value_path = PurePath(value)
        value = str(value_path.with_suffix("")) if value_path.suffix else value

    return value.replace(":", "_").strip()


def format_lora_weight(value):
    text = f"{float(value):.6f}".rstrip("0").rstrip(".")
    return text if text else "0"


def build_lora_tag(lora_name, strength_model, strength_clip, name_mode):
    name = normalize_lora_tag_name(lora_name, name_mode)
    model_text = format_lora_weight(strength_model)
    clip_text = format_lora_weight(strength_clip)
    if abs(float(strength_model) - float(strength_clip)) > 0.001:
        return f"<lora:{name}:{model_text}:{clip_text}>"
    return f"<lora:{name}:{model_text}>"


def item_score(item, query):
    query = str(query).strip().lower()
    if not query:
        return 0
    if query in {RANDOM_LABEL, "random", "\u968f\u673a"}:
        return 0

    item_id = str(item["id"]).lower()
    title = item["title"].lower()
    content = item["content"].lower()
    tags = [tag.lower() for tag in item["tags"]]

    if query == item_id:
        return 120
    if query == title:
        return 110
    if query in title:
        return 90
    if query in tags:
        return 80
    if any(query in tag for tag in tags):
        return 60
    if query in content:
        return 40
    return 0


def find_items(query_text, folder=None, allow_random=False, seed=0):
    items = library_items()
    if folder:
        items = [item for item in items if item["folder"] == folder]

    results = []
    rng = random.Random(seed)
    for query in split_terms(query_text):
        if allow_random and query.lower() in {RANDOM_LABEL, "random", "\u968f\u673a"}:
            if items:
                results.append(rng.choice(items))
            continue
        scored = [(item_score(item, query), item) for item in items]
        scored = [pair for pair in scored if pair[0] > 0]
        if scored:
            scored.sort(key=lambda pair: pair[0], reverse=True)
            results.append(scored[0][1])
    return results


def outfit_content(role, outfit_query):
    if not outfit_query or outfit_query == NONE_LABEL:
        return ""
    outfits = role.get("outfits", [])
    if outfit_query == FIRST_OUTFIT_LABEL:
        if outfits:
            return outfits[0]["content"]
        role_sets = outfit_set_entries_for_role(role)
        return role_sets[0]["content"] if role_sets else ""

    query = outfit_query.strip().lower()
    if "/" in outfit_query:
        role_title, outfit_name = [part.strip() for part in outfit_query.split("/", 1)]
        for item in library_items():
            if item["folder"] != ROLE_FOLDER or item["title"].lower() != role_title.lower():
                continue
            for outfit in item.get("outfits", []):
                if outfit["name"].lower() == outfit_name.lower():
                    return outfit["content"]
        for item in outfit_set_entries():
            set_role_title, set_outfit_name = split_outfit_label(item["title"])
            if set_role_title.lower() == role_title.lower() and set_outfit_name.lower() == outfit_name.lower():
                return item["content"]

    for outfit in outfits:
        name = outfit["name"].lower()
        if query == name or query in name:
            return outfit["content"]
    for item in outfit_set_entries_for_role(role):
        name = outfit_set_name(item).lower()
        if query == name or query in name or query == item["title"].lower():
            return item["content"]

    for item in library_items():
        if item["folder"] != ROLE_FOLDER:
            continue
        for outfit in item.get("outfits", []):
            if query == f"{item['title']} / {outfit['name']}".lower():
                return outfit["content"]
    for item in outfit_set_entries():
        if query == item["title"].lower():
            return item["content"]
    return ""


def role_prompt(role_query, outfit_query, seed):
    roles = find_items(role_query, ROLE_FOLDER, allow_random=True, seed=seed)
    if not roles:
        return ""
    role = roles[0]
    parts = [role["content"]]
    outfit = outfit_content(role, outfit_query)
    if outfit:
        parts.append(outfit)
    return "\n".join(parts)


def split_weight_suffix(text):
    match = re.search(r"(?:^|\s)@([0-9]+(?:\.[0-9]+)?)\s*$", str(text or ""))
    if not match:
        return str(text or "").strip(), None
    weight = match.group(1)
    cleaned = str(text or "")[: match.start()].strip()
    return cleaned, weight


def apply_prompt_weight(text, weight):
    text = str(text or "").strip()
    if not text or not weight:
        return text
    return f"({text}:{weight})"


def is_exclusion_line(text):
    return bool(re.match(r"^-\s*\S+", str(text or "").strip()))


def exclusion_text(text):
    return re.sub(r"^-\s*", "", str(text or "").strip(), count=1).strip()


def exclusion_terms(additions):
    terms = []
    for line in str(additions or "").splitlines():
        text = line.strip()
        if not is_exclusion_line(text):
            continue
        terms.extend(split_terms(exclusion_text(text)))
    return terms


def normalize_prompt_term(text):
    value = str(text or "").strip().lower()
    value = re.sub(r"^\(+|\)+$", "", value)
    value = re.sub(r":[0-9]+(?:\.[0-9]+)?$", "", value)
    value = re.sub(r"\\[()]", "", value)
    value = re.sub(r"[^a-z0-9]+", " ", value)
    return re.sub(r"\s+", " ", value).strip()


def term_contains_exclusion(term, exclusion):
    term_norm = normalize_prompt_term(term)
    exclusion_norm = normalize_prompt_term(exclusion)
    if not term_norm or not exclusion_norm:
        return False
    if term_norm == exclusion_norm:
        return True
    return bool(re.search(rf"(^|\s){re.escape(exclusion_norm)}(\s|$)", term_norm))


def remove_prompt_terms(prompt, exclusions):
    exclusions = [term for term in exclusions if normalize_prompt_term(term)]
    if not prompt or not exclusions:
        return prompt

    kept = []
    for part in str(prompt).split(","):
        text = part.strip()
        if not text:
            continue
        if any(term_contains_exclusion(text, exclusion) for exclusion in exclusions):
            continue
        kept.append(text)
    return ",\n".join(kept) + ("," if kept else "")


def parse_addition_content(text):
    match = re.match(r"^([^:\uff1a]+)[:\uff1a](.+)$", text)
    if not match:
        query, weight = split_weight_suffix(text)
        return "__raw__", query, weight
    alias = match.group(1).strip().lower()
    query, weight = split_weight_suffix(match.group(2).split("#", 1)[0].strip())
    if alias in RAW_ADDITION_ALIASES:
        return "__raw__", query, weight
    folder = FOLDER_ALIASES.get(alias)
    if folder:
        return folder, query, weight
    query, weight = split_weight_suffix(text)
    return "__raw__", query, weight


def parse_addition_line(line):
    text = line.strip()
    if not text or text.startswith("#"):
        return None, None, "", None

    role_index = None
    scoped = re.match(r"^no\.?\s*([123])\s*girls?\b[\s,，:：-]*(.*)$", text, re.IGNORECASE)
    if scoped:
        role_index = int(scoped.group(1))
        text = scoped.group(2).strip()
        if not text:
            return role_index, None, "", None

    folder, query, weight = parse_addition_content(text)
    return role_index, folder, query, weight


def iter_addition_entries(additions):
    current_role_index = None
    for index, line in enumerate(str(additions or "").splitlines()):
        text = line.strip()
        if not text or text.startswith("#"):
            continue
        if is_exclusion_line(text):
            continue

        scoped = re.match(r"^no\.?\s*([123])\s*girls?\b[\s,，:：-]*(.*)$", text, re.IGNORECASE)
        if scoped:
            current_role_index = int(scoped.group(1))
            text = scoped.group(2).strip()
            if not text:
                continue

        reset = re.match(r"^no\.?\s*(global|all|common)\b[\s,，:：-]*(.*)$", text, re.IGNORECASE)
        if reset:
            current_role_index = None
            text = reset.group(2).strip()
            if not text:
                continue

        folder, query, weight = parse_addition_content(text)
        yield index, current_role_index, folder, query, weight


def additions_prompt(additions, seed, role_index=None):
    parts = []
    for index, line_role_index, folder, query, weight in iter_addition_entries(additions):
        if role_index is None and line_role_index is not None:
            continue
        if role_index is not None and line_role_index != role_index:
            continue
        if not query:
            continue
        if folder == "__raw__":
            parts.append(apply_prompt_weight(query, weight))
            continue
        matches = find_items(query, folder, allow_random=True, seed=seed + index)
        if matches:
            parts.extend(apply_prompt_weight(item["content"], weight) for item in matches)
        elif folder is None:
            parts.append(apply_prompt_weight(query, weight))
    return "\n".join(parts)


def combined_additions(additions, manual_prompt):
    return "\n".join(part for part in [str(additions or "").strip(), str(manual_prompt or "").strip()] if part)


def addition_scope_summary(additions):
    groups = {None: [], 1: [], 2: [], 3: []}
    folder_labels = {value: value for value in FOLDER_ALIASES.values()}
    for _, role_index, folder, query, weight in iter_addition_entries(additions):
        if not query:
            continue
        suffix = f" @{weight}" if weight else ""
        if folder == "__raw__":
            text = f"{query}{suffix}"
        elif folder:
            text = f"{folder_labels.get(folder, folder)}: {query}{suffix}"
        else:
            text = f"{query}{suffix}"
        groups.setdefault(role_index, []).append(text)
    return groups


def role_count_tag(role_2, role_3=NONE_LABEL):
    if choice_query(role_3):
        return "3girls"
    if choice_query(role_2):
        return "2girls, lesbian"
    return "1girl, solo"


def numbered_role_prompt(index, text):
    if not text:
        return ""
    return f"no.{index}girl,\n{text}"


def build_unified_prompt(prefix, role_1, outfit_1, role_2, outfit_2, role_3, outfit_3, additions, manual_prompt, seed):
    blocks = []
    scoped_additions = combined_additions(additions, manual_prompt)
    exclusions = exclusion_terms(scoped_additions)
    prefix_prompt = format_to_comfyui("\n".join([prefix_text(prefix), role_count_tag(role_2, role_3)]))
    if prefix_prompt:
        blocks.append(prefix_prompt)

    role_blocks = []
    first = role_prompt(choice_query(role_1), outfit_1, seed)
    first_extra = additions_prompt(scoped_additions, seed + 20, role_index=1)
    if first_extra and not first:
        first = first_extra
    elif first and first_extra:
        first = "\n".join(part for part in [first, first_extra] if part)
    if first:
        role_blocks.append(format_to_comfyui(numbered_role_prompt(1, first)))
    second = role_prompt(choice_query(role_2), outfit_2, seed + 1)
    second_extra = additions_prompt(scoped_additions, seed + 30, role_index=2)
    if second_extra and not second and choice_query(role_2):
        second = second_extra
    elif second and second_extra:
        second = "\n".join(part for part in [second, second_extra] if part)
    if second:
        role_blocks.append(format_to_comfyui(numbered_role_prompt(2, second)))
    third = role_prompt(choice_query(role_3), outfit_3, seed + 2)
    third_extra = additions_prompt(scoped_additions, seed + 40, role_index=3)
    if third_extra and not third and choice_query(role_3):
        third = third_extra
    elif third and third_extra:
        third = "\n".join(part for part in [third, third_extra] if part)
    if third:
        role_blocks.append(format_to_comfyui(numbered_role_prompt(3, third)))
    if role_blocks:
        blocks.append("\nBREAK,\n".join(role_blocks))

    extras = additions_prompt(scoped_additions, seed + 10)
    if extras:
        blocks.append(format_to_comfyui(extras))
    prompt = "\nBREAK,\n".join(block for block in blocks if block)
    return remove_prompt_terms(prompt, exclusions)


def build_negative_prompt(preset, negative_terms):
    parts = []
    if preset == "standard":
        parts.append(
            "censored, worst quality, low quality, displeasing, ugly, grainy, "
            "bad anatomy, jpeg artifacts, poorly drawn, signature, bad hands, "
            "mutated hands, missing fingers, fused fingers, too many fingers"
        )
    for item in library_items():
        if item["folder"] in NEGATIVE_FOLDERS:
            parts.append(item["content"])
    parts.append(negative_terms)
    return format_to_comfyui("\n".join(part for part in parts if part))


def selected_terms_summary(prefix, role_1, outfit_1, role_2, outfit_2, role_3, outfit_3, additions, manual_prompt):
    lines = [f"prefix: {prefix}"]
    if role_1:
        lines.append(f"role_1: {role_1}")
    if outfit_1 and outfit_1 != NONE_LABEL:
        lines.append(f"outfit_1: {outfit_1}")
    if role_2 and role_2 != NONE_LABEL:
        lines.append(f"role_2: {role_2}")
        if outfit_2 and outfit_2 != NONE_LABEL:
            lines.append(f"outfit_2: {outfit_2}")
    if role_3 and role_3 != NONE_LABEL:
        lines.append(f"role_3: {role_3}")
        if outfit_3 and outfit_3 != NONE_LABEL:
            lines.append(f"outfit_3: {outfit_3}")
    addition_groups = addition_scope_summary(combined_additions(additions, manual_prompt))
    for index in (1, 2, 3):
        if addition_groups.get(index):
            lines += ["", f"[role_{index} additions]", *addition_groups[index]]
    if addition_groups.get(None):
        lines += ["", "[global additions]", *addition_groups[None]]
    exclusions = exclusion_terms(combined_additions(additions, manual_prompt))
    if exclusions:
        lines += ["", "[remove from final prompt]", *exclusions]
    return "\n".join(lines)


def preview_payload(data):
    positive = build_unified_prompt(
        data.get("prefix", "anime quality"),
        data.get("role_1", ""),
        data.get("outfit_1", FIRST_OUTFIT_LABEL),
        data.get("role_2", NONE_LABEL),
        data.get("outfit_2", FIRST_OUTFIT_LABEL),
        data.get("role_3", NONE_LABEL),
        data.get("outfit_3", FIRST_OUTFIT_LABEL),
        data.get("additions", ""),
        data.get("manual_prompt", ""),
        int(data.get("seed", 0) or 0),
    )
    selected = selected_terms_summary(
        data.get("prefix", "anime quality"),
        data.get("role_1", ""),
        data.get("outfit_1", FIRST_OUTFIT_LABEL),
        data.get("role_2", NONE_LABEL),
        data.get("outfit_2", FIRST_OUTFIT_LABEL),
        data.get("role_3", NONE_LABEL),
        data.get("outfit_3", FIRST_OUTFIT_LABEL),
        data.get("additions", ""),
        data.get("manual_prompt", ""),
    )
    return {"positive": positive, "selected": selected, "library_path": str(latest_library_path())}


class PromptManagerUnifiedT2ISourceV2:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "prefix": (["illustration quality", "photo quality", "concept art quality", "quality only", "none"],),
                "role_1": (choices_for_folder(ROLE_FOLDER, include_none=True, include_random=True),),
                "outfit_1": (outfit_choices(), {"default": FIRST_OUTFIT_LABEL}),
                "role_2": (choices_for_folder(ROLE_FOLDER, include_none=True, include_random=True),),
                "outfit_2": (outfit_choices(), {"default": FIRST_OUTFIT_LABEL}),
                "role_3": (choices_for_folder(ROLE_FOLDER, include_none=True, include_random=True),),
                "outfit_3": (outfit_choices(), {"default": FIRST_OUTFIT_LABEL}),
                "picker_appearance": (addition_picker_choices(APPEARANCE_FOLDER, SELECT_APPEARANCE_LABEL),),
                "picker_pose": (addition_picker_choices(POSE_FOLDER, SELECT_POSE_LABEL),),
                "picker_scene": (addition_picker_choices(SCENE_FOLDER, SELECT_SCENE_LABEL),),
                "picker_camera": (addition_picker_choices(CAMERA_FOLDER, SELECT_CAMERA_LABEL),),
                "picker_prop": (addition_picker_choices(PROP_FOLDER, SELECT_PROP_LABEL),),
                "picker_clothing": (addition_picker_choices(OUTFIT_FOLDER, SELECT_CLOTHING_LABEL),),
                "picker_lighting": (addition_picker_choices(LIGHTING_FOLDER, SELECT_LIGHTING_LABEL),),
                "additions": ("STRING", {"multiline": True, "default": ""}),
                "manual_prompt": ("STRING", {"multiline": True, "default": ""}),
                "selected_terms_preview": ("STRING", {"multiline": True, "default": ""}),
                "prompt_preview": ("STRING", {"multiline": True, "default": ""}),
                "seed": ("INT", {"default": 0, "min": 0, "max": 0xffffffffffffffff}),
            }
        }

    RETURN_TYPES = ("STRING", "STRING")
    RETURN_NAMES = ("positive", "library_path")
    FUNCTION = "source"
    CATEGORY = "Prompt Manager"

    def source(
        self,
        prefix,
        role_1,
        outfit_1,
        role_2,
        outfit_2,
        role_3,
        outfit_3,
        picker_appearance,
        picker_pose,
        picker_scene,
        picker_camera,
        picker_prop,
        picker_clothing,
        picker_lighting,
        additions,
        manual_prompt,
        selected_terms_preview,
        prompt_preview,
        seed,
    ):
        payload = preview_payload(
            {
                "prefix": prefix,
                "role_1": role_1,
                "outfit_1": outfit_1,
                "role_2": role_2,
                "outfit_2": outfit_2,
                "role_3": role_3,
                "outfit_3": outfit_3,
                "additions": additions,
                "manual_prompt": manual_prompt,
                "seed": seed,
            }
        )
        return (payload["positive"], payload["library_path"])


class PromptManagerLoRASwitchboard:
    def __init__(self):
        self.loaded_loras = {}

    @classmethod
    def INPUT_TYPES(cls):
        required = {
            "model": ("MODEL",),
            "clip": ("CLIP",),
            "master_enabled": ("BOOLEAN", {"default": True}),
            "tag_name_mode": (
                [
                    "relative_with_ext",
                    "relative_no_ext",
                    "basename_with_ext",
                    "basename_no_ext",
                ],
                {"default": "relative_with_ext"},
            ),
            "separator": ("STRING", {"default": ", ", "multiline": False}),
        }

        choices = lora_choices()
        for index in range(1, LORA_SLOT_COUNT + 1):
            required[f"lora_{index}_enabled"] = ("BOOLEAN", {"default": False})
            required[f"lora_{index}_name"] = (choices,)
            required[f"lora_{index}_strength_model"] = (
                "FLOAT",
                {"default": 1.0, "min": -100.0, "max": 100.0, "step": 0.01},
            )
            required[f"lora_{index}_strength_clip"] = (
                "FLOAT",
                {"default": 1.0, "min": -100.0, "max": 100.0, "step": 0.01},
            )

        return {
            "required": required,
            "optional": {
                "positive_prompt": (
                    "STRING",
                    {"default": "", "multiline": True, "forceInput": True},
                ),
            },
        }

    RETURN_TYPES = ("MODEL", "CLIP", "STRING", "STRING", "STRING")
    RETURN_NAMES = ("model", "clip", "lora_tags", "positive_with_loras", "summary")
    FUNCTION = "apply"
    CATEGORY = "Prompt Manager/LoRA"
    DESCRIPTION = "Applies up to 12 switchable LoRAs and emits matching metadata tags."
    SEARCH_ALIASES = ["lora manager", "lora switchboard", "lora toggle", "lora weight"]

    def apply(self, model, clip, master_enabled, tag_name_mode, separator, **kwargs):
        separator = separator if separator is not None else ", "
        positive_prompt = str(kwargs.get("positive_prompt") or "")
        active = []
        skipped = []

        if comfy is None or folder_paths is None:
            raise RuntimeError("LoRA Switchboard must run inside ComfyUI.")

        if master_enabled:
            for index in range(1, LORA_SLOT_COUNT + 1):
                enabled = bool(kwargs.get(f"lora_{index}_enabled", False))
                lora_name = str(kwargs.get(f"lora_{index}_name", LORA_NONE_LABEL) or "").strip()
                strength_model = float(kwargs.get(f"lora_{index}_strength_model", 1.0))
                strength_clip = float(kwargs.get(f"lora_{index}_strength_clip", strength_model))

                if not enabled or not lora_name or lora_name == LORA_NONE_LABEL:
                    continue

                if strength_model == 0 and strength_clip == 0:
                    skipped.append(f"slot {index}: {lora_name} (zero strength)")
                    continue

                lora_path = folder_paths.get_full_path_or_raise("loras", lora_name)
                lora = self._load_lora(lora_path)
                model, clip = comfy.sd.load_lora_for_models(
                    model,
                    clip,
                    lora,
                    strength_model,
                    strength_clip,
                )
                active.append((index, lora_name, strength_model, strength_clip))

        tags = [build_lora_tag(name, sm, sc, tag_name_mode) for _, name, sm, sc in active]
        lora_tags = separator.join(tags)

        if lora_tags and positive_prompt.strip():
            positive_with_loras = f"{lora_tags}{separator}{positive_prompt}"
        elif lora_tags:
            positive_with_loras = lora_tags
        else:
            positive_with_loras = positive_prompt

        summary = self._summary(active, skipped, master_enabled)
        return (model, clip, lora_tags, positive_with_loras, summary)

    def _load_lora(self, lora_path):
        if lora_path not in self.loaded_loras:
            self.loaded_loras[lora_path] = comfy.utils.load_torch_file(lora_path, safe_load=True)

        while len(self.loaded_loras) > LORA_SLOT_COUNT:
            oldest_path = next(iter(self.loaded_loras))
            if oldest_path == lora_path and len(self.loaded_loras) > 1:
                oldest_path = next(path for path in self.loaded_loras if path != lora_path)
            self.loaded_loras.pop(oldest_path, None)

        return self.loaded_loras[lora_path]

    def _summary(self, active, skipped, master_enabled):
        if not master_enabled:
            return "LoRA Switchboard disabled."

        lines = []
        if active:
            lines.append("Active LoRAs:")
            for index, name, strength_model, strength_clip in active:
                lines.append(
                    f"- slot {index}: {name} "
                    f"(model={format_lora_weight(strength_model)}, "
                    f"clip={format_lora_weight(strength_clip)})"
                )
        else:
            lines.append("No active LoRAs.")

        if skipped:
            lines.append("")
            lines.append("Skipped:")
            lines.extend(f"- {item}" for item in skipped)

        lines.append("")
        lines.append("Use lora_tags or positive_with_loras for Image Saver metadata.")
        return "\n".join(lines)


class PromptManagerNegativeSource:
    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {"preset": (["standard", "none"],), "negative_terms": ("STRING", {"multiline": True, "default": ""})}}

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("STRING",)
    FUNCTION = "source"
    CATEGORY = "Prompt Manager"

    def source(self, preset, negative_terms):
        return (build_negative_prompt(preset, negative_terms),)


class PromptManagerUnifiedT2ISource(PromptManagerUnifiedT2ISourceV2):
    @classmethod
    def INPUT_TYPES(cls):
        data = PromptManagerUnifiedT2ISourceV2.INPUT_TYPES()
        required = data["required"]
        required.pop("role_3", None)
        required.pop("outfit_3", None)
        required.pop("picker_lighting", None)
        seed = required.pop("seed")
        required["negative_preset"] = (["standard", "none"],)
        required["negative_terms"] = ("STRING", {"multiline": True, "default": ""})
        required["seed"] = seed
        return data

    def source(
        self,
        prefix,
        role_1,
        outfit_1,
        role_2,
        outfit_2,
        picker_appearance,
        picker_pose,
        picker_scene,
        picker_camera,
        picker_prop,
        picker_clothing,
        additions,
        manual_prompt,
        selected_terms_preview,
        prompt_preview,
        negative_preset,
        negative_terms,
        seed,
    ):
        return super().source(
            prefix,
            role_1,
            outfit_1,
            role_2,
            outfit_2,
            NONE_LABEL,
            FIRST_OUTFIT_LABEL,
            picker_appearance,
            picker_pose,
            picker_scene,
            picker_camera,
            picker_prop,
            picker_clothing,
            SELECT_LIGHTING_LABEL,
            additions,
            manual_prompt,
            selected_terms_preview,
            prompt_preview,
            seed,
        )


NODE_CLASS_MAPPINGS = {
    "PromptManagerUnifiedT2ISourceV2": PromptManagerUnifiedT2ISourceV2,
    "PromptManagerUnifiedT2ISource": PromptManagerUnifiedT2ISource,
    "PromptManagerPickerT2ISource": PromptManagerUnifiedT2ISource,
    "PromptManagerSmartT2ISource": PromptManagerUnifiedT2ISource,
    "PromptManagerLoRASwitchboard": PromptManagerLoRASwitchboard,
    "PromptManagerNegativeSource": PromptManagerNegativeSource,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "PromptManagerUnifiedT2ISourceV2": "Unified T2I Prompt Source v2",
    "PromptManagerUnifiedT2ISource": "Unified T2I Prompt Source",
    "PromptManagerPickerT2ISource": "Picker T2I Prompt Source",
    "PromptManagerSmartT2ISource": "Smart T2I Prompt Source",
    "PromptManagerLoRASwitchboard": "LoRA Switchboard",
    "PromptManagerNegativeSource": "Negative Prompt Source",
}
