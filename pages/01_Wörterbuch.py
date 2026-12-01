
import streamlit as st
import streamlit.components.v1 as components
import os
import re
import base64
import uuid
import html
from source_urls import SOURCE_URLS

CITATION_RE = re.compile(r"[[][^][|]+?[]][|]")


# ---------- Фон всей страницы: banner1.jpg (лёд по бокам) ----------
def set_page_background(path):
    try:
        with open(path, "rb") as f:
            b64 = base64.b64encode(f.read()).decode()
    except FileNotFoundError:
        st.warning(
            f"⚠️ Не найден файл фона: {path}. "
            "Проверь, что он лежит в корне репозитория."
        )
        return

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url(data:image/jpeg;base64,{b64});
            background-size: cover;
            background-repeat: no-repeat;
            background-attachment: fixed;
            background-position: center top;
        }}
        .block-container {{
            background: rgba(255, 255, 255, 0.85);
            border-radius: 20px;
            padding: 2rem 3rem;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


set_page_background("banner1.jpg")


col1, _ = st.columns([1, 5])
with col1:
    if st.button("🔙 Zur Startseite / Назад на главную", type="secondary"):
        st.switch_page("Startseite.py")

st.divider()


CATEGORIES = [
    "Technik",
    "Sprünge",
    "Pirouetten",
    "Schritte",
    "Choreosequenz",
    "Grundelementen",
    "Einzellauf",
    "Paarlauf",
    "Eistanz",
    "Synchroneiskunstlauf",
    "Richterlexikon",
    "Abkürzungen",
    "Zubehör",
]


def normalize_word(word):
    return word.strip().casefold()


def build_highlight_pattern(word, grammar):
    """Собирает регулярку для подсветки любых форм глагола в примере."""
    prefixes = [
        "ab", "an", "auf", "aus", "bei", "ein", "mit", "nach",
        "vor", "zu", "weg", "zurück", "her", "hoch", "empor", "um",
    ]

    word_lower = word.lower()
    prefix = None

    for p in prefixes:
        if word_lower.startswith(p) and len(word_lower) > len(p):
            prefix = p
            break

    aux_re = re.compile(
        r"^(ist|hat|sind|haben|war|waren|wird|werden|sei|sein)\s+",
        re.IGNORECASE,
    )

    forms = {word}

    if word_lower.endswith(" (sich)"):
        stem = word_lower[:-7].strip()
        forms.add("sich")
        forms.add(stem)
        forms.add(f"sich {stem}")

    if prefix:
        base_form = word_lower[len(prefix):]
        forms.add(base_form)

    if grammar:
        match = re.search(r"\((.*?)\)", grammar)
        if match:
            saw_separated = False

            for part in match.group(1).split(","):
                part = aux_re.sub("", part.strip())
                if not part:
                    continue

                forms.add(part)

                if prefix:
                    tokens = part.split()

                    if tokens[-1].lower() == prefix:
                        stem_part = " ".join(tokens[:-1])
                        forms.add(stem_part)
                        forms.add(prefix + stem_part)
                        saw_separated = True
                    elif tokens[0].lower() == prefix:
                        forms.add(" ".join(tokens[1:]))

            if saw_separated:
                forms.add(prefix)

    for form in list(forms):
        form_lower = form.lower()
        if form_lower.endswith("en") and len(form_lower) > 5:
            forms.add(form[:-2])

    pieces = sorted(
        {re.escape(f) for f in forms if f},
        key=len,
        reverse=True,
    )

    short_endings = r"(?:est|end|ete|ten|tet|st|te|en|et|t|n|e)?"

    built = []
    for piece in pieces:
        if len(piece) >= 6:
            built.append(piece + r"\w*")
        else:
            built.append(piece + short_endings)

    return rf"\b({'|'.join(built)})\b"


def parse_entry(line):
    fields = [field.strip() for field in line.split("|")]
    if len(fields) < 3:
        return None

    word = fields[0]
    pos_raw = fields[1]

    if re.search(r"[\u0400-\u04FF]", fields[2]):
        grammar_raw = ""
        translation = fields[2]
        rest = fields[3:]
    else:
        if len(fields) < 4:
            return None

        grammar_raw = fields[2]
        translation = fields[3]
        rest = fields[4:]

    grammar_display = f"{pos_raw}, {grammar_raw}" if grammar_raw else pos_raw
    is_noun = pos_raw.lower() == "substantiv"

    cases = None
    extra = []

    start_idx = -1
    for i, value in enumerate(rest):
        if value and re.match(
            r"^(der|die|das|des|dem|den)\b",
            value,
            re.IGNORECASE,
        ):
            start_idx = i
            break

    if start_idx != -1:
        if start_idx + 8 <= len(rest):
            cases = rest[start_idx:start_idx + 8]
            extra = rest[start_idx + 8:]
        elif start_idx + 4 <= len(rest):
            cases = rest[start_idx:start_idx + 4]
            extra = rest[start_idx + 4:]
        else:
            extra = rest
    else:
        extra = rest

    image_name = ""
    video_name = ""
    cleaned_extra = []

    for item in reversed(extra):
        item_stripped = item.strip()

        if item_stripped.lower().endswith(
            (".jpg", ".jpeg", ".png", ".gif", ".webp")
        ):
            image_name = item_stripped
        elif item_stripped.lower().endswith(".mp4"):
            video_name = item_stripped
        else:
            cleaned_extra.insert(0, item)

    extra = cleaned_extra

    sections = {}
    current_key = None
    current_text = []

    rubric_pattern = re.compile(
        r"^(Definition|Herkunft|Beispiel des Gebrauchs|"
        r"Bedeutungsverwandte Wörter):\s*(.*)$",
        re.IGNORECASE,
    )

    key_names = {
        "definition": "Definition",
        "herkunft": "Herkunft",
        "beispiel des gebrauchs": "Beispiel des Gebrauchs",
        "bedeutungsverwandte wörter": "Bedeutungsverwandte Wörter",
    }

    for item in extra:
        item = item.strip()
        if not item:
            continue

        match = rubric_pattern.match(item)
        if match:
            if current_key is not None:
                sections[current_key] = "\n\n".join(current_text).strip()

            current_key = key_names.get(
                match.group(1).lower(),
                match.group(1),
            )
            start_text = match.group(2).strip()
            current_text = [start_text] if start_text else []
        elif current_key is not None:
            current_text.append(item)

    if current_key is not None:
        sections[current_key] = "\n\n".join(current_text).strip()

    cross_refs = [
        reference.strip()
        for reference in re.split(
            r"[,;]",
            sections.get("Bedeutungsverwandte Wörter", ""),
        )
        if reference.strip()
    ]

    return {
        "word": word,
        "grammar": grammar_display,
        "translation": translation,
        "cases": cases,
        "image": image_name,
        "video": video_name,
        "sections": sections,
        "cross_refs": cross_refs,
        "is_noun": is_noun,
    }


@st.cache_data
def load_dictionary(file_path="dictionary_new.txt"):
    entries = []

    if not os.path.exists(file_path):
        st.warning(f"Файл {file_path} не найден!")
        return entries

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith(("Abkürzungen", "—")):
                continue

            entry = parse_entry(line)
            if entry:
                entries.append(entry)

    return entries


@st.cache_data
def load_categories(file_path="categories.txt"):
    categories = {}

    if not os.path.exists(file_path):
        return categories

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#"):
                continue

            parts = [part.strip() for part in line.split("|")]
            if len(parts) < 2:
                continue

            left, category = parts[0], parts[1]
            word = left.split(" - ", 1)[0].strip()
            categories.setdefault(word.lower(), []).append(category)

    return categories


@st.cache_data
def load_abbreviations(file_path="categories.txt"):
    abbreviations = []

    if not os.path.exists(file_path):
        return abbreviations

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#"):
                continue

            parts = [part.strip() for part in line.split("|")]
            if len(parts) < 2 or parts[1] != "Abkürzungen":
                continue

            left = parts[0]
            chunks = [chunk.strip() for chunk in left.split(" - ")]

            if len(chunks) >= 3:
                abbreviation = chunks[0]
                german = " - ".join(chunks[1:-1])
                translation = chunks[-1]
            elif len(chunks) == 2:
                abbreviation, german = chunks
                translation = ""
            else:
                abbreviation, german, translation = left, "", ""

            abbreviations.append({
                "word": german or abbreviation,
                "abbr": abbreviation,
                "grammar": "Abkürzung",
                "translation": translation,
                "cases": None,
                "image": "",
                "sections": {},
                "cross_refs": [],
                "is_noun": False,
            })

    return abbreviations


def find_image_by_word(word, images_dir="images"):
    if not os.path.exists(images_dir):
        return None

    word_lower = word.lower()
    extensions = [".gif", ".jpg", ".jpeg", ".png", ".webp"]

    for extension in extensions:
        candidate = os.path.join(images_dir, word_lower + extension)
        if os.path.exists(candidate):
            return candidate

    return None


def find_audio_by_word(word, audio_dir="audio"):
    """Ищет аудиофайл в папке audio по имени слова."""
    if not os.path.exists(audio_dir):
        return None

    word_lower = word.lower()
    extensions = [".mp3", ".wav", ".ogg", ".m4a", ".flac"]

    for extension in extensions:
        candidate = os.path.join(audio_dir, word_lower + extension)
        if os.path.exists(candidate):
            return candidate

    return None


def show_gif(gif_path, width=150):
    with open(gif_path, "rb") as file:
        contents = file.read()

    data_url = base64.b64encode(contents).decode("utf-8")

    st.markdown(
        f'<img src="data:image/gif;base64,{data_url}" width="{width}">',
        unsafe_allow_html=True,
    )


def show_audio_icon(audio_path):
    """Показывает кнопку для прослушивания произношения."""
    with open(audio_path, "rb") as audio_file:
        audio_data = base64.b64encode(audio_file.read()).decode("ascii")

    mime_types = {
        ".mp3": "audio/mpeg",
        ".wav": "audio/wav",
        ".ogg": "audio/ogg",
        ".m4a": "audio/mp4",
        ".flac": "audio/flac",
    }

    extension = os.path.splitext(audio_path)[1].lower()
    mime_type = mime_types.get(extension, "audio/mpeg")
    player_id = f"p_{uuid.uuid4().hex}"

    components.html(
        f"""
        <!doctype html>
        <html lang="de">
        <head>
        <meta charset="utf-8">
        <style>
            html, body {{ margin: 0; padding: 0; background: transparent; }}
            .audio-row {{
                display: flex; align-items: center; gap: 10px; min-height: 48px;
                font: 600 14px -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
                color: #31333f;
            }}
            .audio-btn {{
                display: inline-flex; align-items: center; justify-content: center;
                width: 44px; height: 44px; padding: 0; flex-shrink: 0;
                border: 1px solid #dce0e5; border-radius: 50%;
                color: #31333f; background: #f4f5f7; cursor: pointer;
                transition: background 0.15s, border-color 0.15s;
            }}
            .audio-btn:hover {{ background: #e8ebef; }}
            .audio-btn:focus-visible {{
                outline: 2px solid #2563eb; outline-offset: 2px;
            }}
            .audio-btn[aria-pressed="true"] {{
                color: #1d4ed8; background: #e8efff; border-color: #93b4ff;
            }}
            .audio-error {{ font-size: 12px; font-weight: 400; color: #b42318; }}
        </style>
        </head>
        <body>
        <div class="audio-row">
            <span>Aussprache:</span>
            <button class="audio-btn" type="button" id="{player_id}_button"
                    title="Aussprache anhören" aria-label="Aussprache anhören"
                    aria-pressed="false">
                <svg width="22" height="22" viewBox="0 0 24 24" fill="none"
                     stroke="currentColor" stroke-width="1.8" stroke-linecap="round"
                     stroke-linejoin="round" aria-hidden="true">
                    <path d="M11 5 6 9H3v6h3l5 4V5Z"></path>
                    <path d="M15 8a6 6 0 0 1 0 8M18 5a10 10 0 0 1 0 14"></path>
                </svg>
            </button>
            <span id="{player_id}_error" class="audio-error" role="status"></span>
        </div>
        <audio id="{player_id}" preload="none" hidden
               src="data:{mime_type};base64,{audio_data}"></audio>
        <script>
            const audio = document.getElementById("{player_id}");
            const button = document.getElementById("{player_id}_button");
            const error = document.getElementById("{player_id}_error");

            function updateButton(playing) {{
                button.setAttribute("aria-pressed", String(playing));
                const label = playing ? "Wiedergabe stoppen" : "Aussprache anhören";
                button.setAttribute("aria-label", label);
                button.title = label;
            }}

            button.addEventListener("click", async () => {{
                error.textContent = "";

                if (!audio.paused && !audio.ended) {{
                    audio.pause();
                    audio.currentTime = 0;
                    return;
                }}

                try {{
                    audio.currentTime = 0;
                    await audio.play();
                }} catch (err) {{
                    updateButton(false);
                    error.textContent = "Audio nicht verfügbar.";
                }}
            }});

            audio.addEventListener("play", () => updateButton(true));
            audio.addEventListener("pause", () => updateButton(false));
            audio.addEventListener("ended", () => updateButton(false));
            audio.addEventListener("error", () => {{
                updateButton(false);
                error.textContent = "Audio nicht verfügbar.";
            }});
        </script>
        </body>
        </html>
        """,
        height=52,
        scrolling=False,
    )


def show_cases_table(cases):
    case_names = ["Nom.", "Gen.", "Dat.", "Akk."]

    if len(cases) == 8:
        rows = [
            f"<tr><th>{case_names[i]}</th>"
            f"<td>{html.escape(cases[i])}</td>"
            f"<td>{html.escape(cases[i + 4])}</td></tr>"
            for i in range(4)
        ]
    elif len(cases) == 4:
        rows = [
            f"<tr><th>{case_names[i]}</th>"
            f"<td>—</td>"
            f"<td>{html.escape(cases[i])}</td></tr>"
            for i in range(4)
        ]
    else:
        return

    st.markdown(
        """
        <style>
        .cases-table {
            width: 100%;
            table-layout: fixed;
            border-collapse: collapse;
        }
        .cases-table th,
        .cases-table td {
            border-bottom: 1px solid rgba(128, 128, 128, 0.25);
            padding: 0.5rem;
        }
        .cases-table th:first-child {
            text-align: left;
            width: 24%;
        }
        .cases-table td {
            text-align: left;
            overflow-wrap: anywhere;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        "<table class='cases-table'>"
        "<thead><tr><th>Kasus</th><th>Sing.</th><th>Pl.</th></tr></thead>"
        "<tbody>" + "".join(rows) + "</tbody></table>",
        unsafe_allow_html=True,
    )


def show_entry_details(entry, images_dir="images", audio_dir="audio"):
    """Показывает полную информацию о термине внутри модального окна."""
    word = entry["word"]
    grammar = entry["grammar"]
    cases = entry["cases"]
    sections = entry["sections"]
    is_noun = entry["is_noun"]
    image_name = entry["image"]
    video_name = entry.get("video", "")
    abbreviation = entry.get("abbr")

    # Произношение отображается над грамматикой
    if not abbreviation:
        audio_path = find_audio_by_word(word, audio_dir)
        if audio_path:
            show_audio_icon(audio_path)

    st.markdown("### 📊 Grammatik / Form")

    if is_noun and cases:
        article = cases[0].split()[0]
        grammar_parts = grammar.split(",", 1)
        gender = grammar_parts[1].strip() if len(grammar_parts) > 1 else ""

        st.markdown(
            f"**{article} {word}**: Substantiv "
            f"({gender.capitalize()})"
        )

        show_cases_table(cases)
    else:
        if abbreviation:
            st.markdown(f"**{abbreviation}**: Abkürzung")
        else:
            marker = ""
            if "vi." in grammar:
                marker = "vi"
            elif "vt." in grammar:
                marker = "vt"

            clean_type = grammar
            if marker == "vi":
                clean_type = clean_type.replace("vi.", "").strip().strip(",")
            elif marker == "vt":
                clean_type = clean_type.replace("vt.", "").strip().strip(",")

            if marker:
                st.markdown(f"**{word}**: {marker} / {clean_type}")
            else:
                st.markdown(f"**{word}**: {clean_type}")

    if sections:
        st.markdown("### ℹ️ Zusätzliche Informationen (Beispiele etc.)")

        for key in ["Definition", "Herkunft", "Beispiel des Gebrauchs"]:
            if not sections.get(key):
                continue

            text = html.escape(sections[key]).replace("\n", "<br>")

            if key == "Beispiel des Gebrauchs":
                word_escaped = html.escape(word)

                st.markdown(
                    f'<p style="margin-bottom: 0.25rem;">'
                    f"<strong>Verwendungsbeispiel für "
                    f"›{word_escaped}‹</strong></p>",
                    unsafe_allow_html=True,
                )

                grammar = entry.get("grammar", "")
                pattern = build_highlight_pattern(word, grammar)

                # Вырезаем источник из текста, чтобы он не попал в подсветку
                match_source = re.search(r"\s*(\[.*?\])\s*$", text)
                source_text = ""
                display_text = text

                if match_source:
                    source_text = match_source.group(1)
                    display_text = text[:match_source.start()].strip()

                    source_url = SOURCE_URLS.get(source_text)
                    if source_url:
                        source_html = (
                            f'<a href="{source_url}" target="_blank"'
                            f' style="color: #666; text-decoration: none;'
                            f' transition: color 0.2s;">'
                            f'{html.escape(source_text)}</a>'
                            f'<style>a[href]:hover {{ color: #333; }}</style>'
                        )
                    else:
                        source_html = html.escape(source_text)

                beispiel_hl = re.sub(
                    pattern,
                    r'<span style="font-weight: bold; '
                    r'font-style: italic;">\1</span>',
                    display_text,
                    flags=re.IGNORECASE,
                )

                if source_text:
                    st.markdown(
                        f'<p style="text-align: justify; line-height: 1.4;">'
                        f'<span style="font-style: italic;">{beispiel_hl}</span>'
                        f'<span style="font-size: 0.85rem; color: #666; '
                        f'margin-left: 0.5rem;">{source_html}</span>'
                        f"</p>",
                        unsafe_allow_html=True,
                    )
                else:
                    st.markdown(
                        f'<p style="text-align: justify; line-height: 1.4;">'
                        f'<span style="font-style: italic;">'
                        f"{beispiel_hl}</span></p>",
                        unsafe_allow_html=True,
                    )
            else:
                title = html.escape(key)
                st.markdown(
                    f'<p style="text-align: justify; line-height: 1.5;">'
                    f"<strong>{title}:</strong> "
                    f'<span style="font-style: italic;">{text}</span></p>',
                    unsafe_allow_html=True,
                )

    cross_refs = entry.get("cross_refs", [])

    if cross_refs:
        st.markdown("### 🔗 Bedeutungsverwandte Wörter")

        st.markdown(
            """
            <style>
            .st-key-crossrefs [data-testid="stButton"] button {
                width: auto !important;
                min-height: 0 !important;
                padding: 0.2rem 0 !important;
                background: transparent !important;
                border: none !important;
                box-shadow: none !important;
                color: #2563eb !important;
                justify-content: flex-start !important;
            }

            .st-key-crossrefs [data-testid="stButton"] button:hover {
                background: transparent !important;
                color: #1d4ed8 !important;
                text-decoration: underline;
            }
            </style>
            """,
            unsafe_allow_html=True,
        )

        with st.container(key="crossrefs"):
            for index, reference in enumerate(cross_refs):
                target = entries_by_key.get(normalize_word(reference))

                if target:
                    target_key = normalize_word(target["word"])

                    if st.button(
                        f"↗ {reference}",
                        key=f"xref_{normalize_word(word)}_{index}",
                        use_container_width=False,
                    ):
                        st.session_state["active_entry_key"] = target_key
                else:
                    st.caption(f"{reference} — Eintrag nicht найден")

    # Медиа: показываем только после нажатия кнопки
    image_path = None

    if not abbreviation:
        if image_name:
            candidate = os.path.join(images_dir, image_name)
            if os.path.exists(candidate):
                image_path = candidate

        if image_path is None:
            image_path = find_image_by_word(word, images_dir)

    video_path = None
    if video_name:
        candidate = os.path.join(images_dir, video_name)
        if os.path.exists(candidate):
            video_path = candidate

    if image_path or video_path:
        media_key = f"show_media_{normalize_word(word)}"
        button_key = f"show_media_button_{normalize_word(word)}"
        if st.button(
            "🖼️ Illustration / Video anzeigen",
            key=button_key,
        ):
            st.session_state[media_key] = True

        if st.session_state.get(media_key, False):
            if image_path:
                st.markdown("### 🖼️ Illustration")
                if image_path.lower().endswith(".gif"):
                    show_gif(image_path, width=400)
                else:
                    st.image(image_path, width=250)

            if video_path:
                st.markdown("### 🎬 Video")
                st.video(video_path)


@st.dialog(" ", width="large")
def open_entry_dialog():
    entry_key = st.session_state.get("active_entry_key")
    entry = entries_by_key.get(entry_key)

    if not entry:
        st.info("Eintrag nicht gefunden.")
        return

    word = entry["word"]
    abbreviation = entry.get("abbr")

    if abbreviation:
        st.markdown(f"### **{abbreviation}** — {word}")
    elif entry["is_noun"] and entry["cases"]:
        article = entry["cases"][0].split()[0]
        st.markdown(f"### **{word}, {article}**")
    else:
        st.markdown(f"### **{word}**")

    st.markdown(
        f"<p style='font-size:20px;'><b>{entry['translation']}</b></p>",
        unsafe_allow_html=True,
    )

    show_entry_details(entry)


def show_card(entry, button_key):
    abbreviation = entry.get("abbr")

    with st.container(border=True):
        if abbreviation:
            st.markdown(f"### **{abbreviation}** — {entry['word']}")
        elif entry["is_noun"] and entry["cases"]:
            article = entry["cases"][0].split()[0]
            st.markdown(f"### **{entry['word']}, {article}**")
        else:
            st.markdown(f"### **{entry['word']}**")

        st.markdown(
            f"<p style='font-size:20px;'><b>{entry['translation']}</b></p>",
            unsafe_allow_html=True,
        )

        if st.button(
            "Mehr erfahren",
            key=button_key,
            use_container_width=True,
        ):
            st.session_state["active_entry_key"] = normalize_word(entry["word"])
            open_entry_dialog()


st.markdown(
    """
    <style>
    [data-testid="stHeader"] {
        background: rgba(255, 255, 255, 0);
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(255, 255, 255, 0.78);
        border: 1px solid rgba(177, 205, 225, 0.65);
        border-radius: 16px;
        box-shadow: 0 6px 22px rgba(56, 91, 120, 0.08);
    }

    [data-testid="stDialog"] > div {
        width: min(90vw, 700px) !important;
        max-width: min(90vw, 700px) !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


st.title("📖 Deutsch-russisches Wörterbuch der Eiskunstlauf-Terminologie")

try:
    entries = load_dictionary("dictionary_new.txt")
    entries += load_abbreviations("categories.txt")
    st.success(f"✅ Hochgeladene Einträge: {len(entries)}")
except FileNotFoundError:
    st.error("❌ Файл dictionary_new.txt не найден!")
    entries = []
except Exception as error:
    st.error(f"Ошибка: {error}")
    entries = []


# Индекс терминов и аббревиатур для перекрёстных ссылок
entries_by_key = {}

for entry in entries:
    entry.setdefault("cross_refs", [])
    entries_by_key.setdefault(normalize_word(entry["word"]), entry)

    abbreviation = entry.get("abbr")
    if abbreviation:
        entries_by_key.setdefault(normalize_word(abbreviation), entry)


categories_map = load_categories("categories.txt")

search = st.text_input("🔍 Wortsuche (Deutsch oder Russisch)", "")

if search:
    search_lower = search.lower()
    filtered = [
        entry
        for entry in entries
        if search_lower in entry["word"].lower()
        or search_lower in entry["translation"].lower()
    ]
else:
    filtered = entries

st.write(f"Einträge: {len(filtered)}")

tab_names = ["Alle"] + CATEGORIES
tabs = st.tabs(tab_names)

for tab, category_name in zip(tabs, tab_names):
    with tab:
        if category_name == "Alle":
            category_entries = filtered
        else:
            category_entries = [
                entry
                for entry in filtered
                if category_name
                in categories_map.get(
                    entry.get("abbr", entry["word"]).lower(),
                    [],
                )
            ]

        if not category_entries:
            st.info(f"В категории «{category_name}» пока нет записей.")
        else:
            st.write(
                f"Gefunden in der Kategorie «{category_name}»: "
                f"{len(category_entries)}"
            )

            columns = st.columns(3)

            for idx, entry in enumerate(category_entries):
                with columns[idx % 3]:
                    show_card(
                        entry,
                        button_key=f"details_{category_name}_{idx}",
                    )


