
import streamlit as st
import base64

# ---------- Фон всей страницы: banner1.jpg (лёд по бокам) ----------
def set_page_background(path):
    try:
        with open(path, "rb") as f:
            b64 = base64.b64encode(f.read()).decode()
    except FileNotFoundError:
        st.warning(f"⚠️ Не найден файл фона: {path}. Проверь, что он лежит в корне репозитория.")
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
        
        /* Полупрозрачная подложка под контент, чтобы текст читался даже на узорах льда */
        .block-container {{
            background: rgba(255, 255, 255, 0.85);
            border-radius: 20px;
            padding: 2rem 3rem;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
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

# ---------------------------------------------------------------
# Заголовок
# ---------------------------------------------------------------
st.title("📚 Wörterbuchzonen und Markierungen / Словарные зоны и пометы")


st.markdown(
    """
    <div style="text-align: justify;">
    Diese Seite zeigt, wie ein Wörterbuchartikel aufgebaut ist, welche Zonen
    er enthält und welche Markierungen im Wörterbuch verwendet werden.
    Alle Beispiele stammen direkt aus der Datenbasis des Wörterbuchs.
    </div>
    <div style="text-align: justify; margin-top: 0.5rem;">
    На этой странице показано, как устроена словарная статья: из каких зон она состоит
    и какие пометы используются в словаре. Все примеры взяты непосредственно из
    словарной базы данных.
    </div>
    """,
    unsafe_allow_html=True,
)

tab_de, tab_ru = st.tabs(["🇩🇪 Deutsch", "🇷🇺 Русский"])

# ---------- Вспомогательная функция: статья как единая таблица ----------
def artikel_tabelle(zeilen):
    """zeilen — список пар (зона, html-содержимое). Рендерит статью одной таблицей."""
    html = """
    <style>
    .artikel-tabelle, .artikel-tabelle table {
        border-collapse: collapse;
        width: 100%;
        font-size: 0.95rem;
    }
    .artikel-tabelle td, .artikel-tabelle th {
        border: 1px solid rgba(128,128,128,0.4);
        padding: 8px 12px;
        vertical-align: top;
    }
    .artikel-tabelle td:first-child {
        width: 32%;
        font-weight: 600;
    }
    .artikel-tabelle .dekl td {
        padding: 4px 10px;
    }
    </style>
    <table class="artikel-tabelle">
    """
    for zone, inhalt in zeilen:
        html += f"<tr><td>{zone}</td><td>{inhalt}</td></tr>"
    html += "</table>"
    st.markdown(html, unsafe_allow_html=True)

# ===============================================================
# НЕМЕЦКАЯ ВЕРСИЯ (первая)
# ===============================================================
with tab_de:

    st.subheader("Struktur eines Wörterbuchartikels (Zonen)")

    st.markdown("""
    <div style="text-align: justify;">
    Jeder Wörterbuchartikel folgt einem einheitlichen Schema aus einer Abfolge
    von <b>Wörterbuchzonen</b>: Stichwort, Übersetzung, Aussprache 🔊, 📊 Grammatik / Form,
    ℹ️ Zusätzliche Informationen (Beispiele etc.), 🔗 Bedeutungsverwandte Wörter und
    Illustration. Die Zusammensetzung hängt von der Wortart ab: Bei Substantiven enthält
    der Block <b>📊 Grammatik / Form</b> die vollständige Tabelle der Wortbildung (Kasus,
    Sing., Pl.), bei Verben die drei Stammformen. Die Zonen <b>Definition</b>, <b>Herkunft</b>
    und <b>Verwendungsbeispiel für ›…‹</b> sind im Block <b>ℹ️ Zusätzliche Informationen
    (Beispiele etc.)</b> zusammengefasst — jede Rubrik beginnt in einer eigenen Zeile.
    </div>
    """, unsafe_allow_html=True)
    
    
    with st.expander("🧊 Beispiel 1: Substantiv — „Axel“", expanded=True):
        artikel_tabelle([
            ("Stichwort", "Axel, der"),
            ("Übersetzung", "аксель"),
            ("Aussprache 🔊", "axel.mp3"),
            ("📊 Grammatik / Form",
                "der Axel: Substantiv (Maskulinum)"
                "<table class=\"dekl\">"
                "<tr><th>Kasus</th><th>Sing.</th><th>Pl.</th></tr>"
                "<tr><td><b>Nom.</b></td><td>der Axel</td><td>die Axel</td></tr>"
                "<tr><td><b>Gen.</b></td><td>des Axels</td><td>der Axel</td></tr>"
                "<tr><td><b>Dat.</b></td><td>dem Axel</td><td>den Axeln</td></tr>"
                "<tr><td><b>Akk.</b></td><td>den Axel</td><td>die Axel</td></tr>"
                "</table>"),
            ("ℹ️ Zusätzliche Informationen (Beispiele etc.)",
                "<b>Definition:</b> von der Außenkante des linken Fußes vorwärts ausgeführter "
                "Sprung, bei dem der Läufer bzw. die Läuferin nach einer Umdrehung "
                "rückwärtslaufend mit der Außenkante des rechten Fußes wieder aufsetzt<br><br>"
                "<b>Herkunft:</b> nach dem norwegischen Eiskunstläufer Axel Paulsen<br><br>"
                "<b>Verwendungsbeispiel für ›Axel‹:</b> „Bis heute gilt der Axel als der "
                "schwierigste aller Grundsprünge.“"),
            ("🔗 Bedeutungsverwandte Wörter", "Doppelaxel, Dreifachaxel, Vierfachaxel"),
            ("🖼️ Illustration", "axel.jpg"),
        ])

    with st.expander("🏃 Beispiel 2: Verb — „abheben“"):
        artikel_tabelle([
            ("Stichwort", "abheben"),
            ("Übersetzung", "отрываться от льда"),
            ("Aussprache 🔊", "abheben.mp3"),
            ("📊 Grammatik / Form", "starkes Verb (hebt ab, hob ab, hat abgehoben), vi."),
            ("ℹ️ Zusätzliche Informationen (Beispiele etc.)",
                "<b>Definition:</b> sich in die Luft erheben<br><br>"
                "<b>Verwendungsbeispiel für ›abheben‹:</b> „Durch energische Kniestreckung "
                "heben Spitzenschritte vom Eis ab, werden zu Hüpfern oder gar kleinen "
                "Sprüngen.“"),
        ])

    with st.expander("↔️ Beispiel 3: Adverb — „auswärts“"):
        artikel_tabelle([
            ("Stichwort", "auswärts"),
            ("Übersetzung", "наружу, на наружном ребре"),
            ("Aussprache 🔊", "auswärts.mp3"),
            ("📊 Grammatik / Form", "Adverb"),
            ("ℹ️ Zusätzliche Informationen (Beispiele etc.)",
                "<b>Definition:</b> Lauf auf der Außenkante<br><br>"
                "<b>Verwendungsbeispiel für ›auswärts‹:</b> „Beim Dreierschritt vorwärts "
                "auswärts erfolgt der Einlauf Lva, linker Arm und linke Körperseite vorn.“"),
            ("🔗 Bedeutungsverwandte Wörter", "Außenkante"),
        ])

    with st.expander("3️⃣ Beispiel 4: Adjektiv — „dreifach“"):
        artikel_tabelle([
            ("Stichwort", "dreifach"),
            ("Übersetzung", "тройной, в три оборота"),
            ("Aussprache 🔊", "dreifach.mp3"),
            ("📊 Grammatik / Form", "Adjektiv"),
            ("ℹ️ Zusätzliche Informationen (Beispiele etc.)",
                "<b>Definition:</b> mit 3 Umdrehungen<br><br>"
                "<b>Verwendungsbeispiel für ›dreifach‹:</b> „Wer den dreifachen Axel "
                "beherrscht, sollte auch Flughöhe und Drehfähigkeit zur Ausführung des "
                "vierfachen Toeloops haben.“"),
        ])

    with st.expander("✅ Beispiel 5: partizipiales Adjektiv — „gestanden“"):
        artikel_tabelle([
            ("Stichwort", "gestanden"),
            ("Übersetzung", "выстоянный, получившийся (прыжок)"),
            ("Aussprache 🔊", "gestanden.mp3"),
            ("📊 Grammatik / Form", "partizipiales Adjektiv, pp."),
            ("ℹ️ Zusätzliche Informationen (Beispiele etc.)",
                "<b>Definition:</b> die Landung auf einem Fuß durchgeführt ist<br><br>"
                "<b>Verwendungsbeispiel für ›gestanden‹:</b> „Nachdem ich den Vierfach-Lutz "
                "und den Vierfach-Flip gestanden und den Dreifach-Axel gemacht hatte – das "
                "waren die drei wichtigsten Elemente – habe ich beim Rittberger ein wenig "
                "die Konzentration verloren.“"),
        ])

    st.subheader("Verwendete Markierungen")

    st.markdown("""
    | Markierung | Bedeutung | Beispiele aus dem Wörterbuch |
    | --- | --- | --- |
    | **Substantiv + Genus** | Substantiv mit Genusangabe: maskulinum / femininum / neutrum | Axel *(maskulinum)*, Pirouette *(femininum)*, Kufentuch *(neutrum)* |
    | **starkes Verb** | Starkes Verb (mit Stammformen: 3. Pers. Sg. / Präteritum / Perfekt) | abheben (hebt ab, hob ab, hat abgehoben), auslaufen, gleiten |
    | **schwaches Verb** | Schwaches Verb | abrollen, landen, tippen |
    | **vi.** | Intransitives Verb | abspringen, bremsen, stürzen |
    | **vt.** | Transitives Verb | ausführen, einnehmen, ausstrecken |
    | **vi./vt.** | Verb in beiden Verwendungen | beugen |
    | **trennbar** | Trennbares Präfix | durchführen |
    | **Adverb** | Adverb | auswärts, einwärts, rückwärts, vorwärts |
    | **Adjektiv** | Adjektiv | dreifach, doppelt, vierfach, einfach |
    | **partizipiales Adjektiv (pp.)** | Deverbalives Adjektiv (Partizip) | gestanden, getippt, gestreckt, gespreizt, unterrotiert |
    """)

    st.markdown(
        """
        <div style="text-align: justify; background-color: rgba(48, 126, 194, 0.08);
        border: 1px solid rgba(48, 126, 194, 0.4); border-radius: 10px;
        padding: 1rem 1.25rem;">
        ℹ️ Die Markierungen bilden das <b>tatsächliche System des Wörterbuchs</b> ab:
        bei Substantiven werden Genus und vollständige Deklination erfasst, bei Verben
        der Konjugationstyp (stark/schwach), Transitivität und trennbare Präfixe,
        bei Adjektiven der Unterschied zwischen eigentlichen Adjektiven und deverbaliven
        Bildungen (pp.).
        </div>
        """,
        unsafe_allow_html=True,
    )
# ===============================================================
# РУССКАЯ ВЕРСИЯ (вторая)
# ===============================================================
with tab_ru:

    st.subheader("Структура словарной статьи (зоны)")

    st.markdown("""
    <div style="text-align: justify;">
    Каждая словарная статья построена по единой схеме — из последовательности
    <b>словарных зон</b>: Stichwort, Übersetzung, Aussprache 🔊, 📊 Grammatik / Form,
    ℹ️ Zusätzliche Informationen (Beispiele etc.), 🔗 Bedeutungsverwandte Wörter и
    Illustration. Состав зон зависит от части речи: у существительных блок
    <b>📊 Grammatik / Form</b> содержит полную таблицу словоизменения (Kasus, Sing.,
    Pl.), у глаголов — три основные формы. Зоны <b>Definition</b>, <b>Herkunft</b> и
    <b>Verwendungsbeispiel für ›…‹</b> объединены в блок <b>ℹ️ Zusätzliche Informationen
    (Beispiele etc.)</b> — каждая рубрика начинается с новой строки.
    </div>
    """, unsafe_allow_html=True)
    
    with st.expander("🧊 Пример 1: Substantiv — «Axel»", expanded=True):
        artikel_tabelle([
            ("Stichwort", "Axel, der"),
            ("Übersetzung", "аксель"),
            ("Aussprache 🔊", "axel.mp3"),
            ("📊 Grammatik / Form",
                "der Axel: Substantiv (Maskulinum)"
                "<table class=\"dekl\">"
                "<tr><th>Kasus</th><th>Sing.</th><th>Pl.</th></tr>"
                "<tr><td><b>Nom.</b></td><td>der Axel</td><td>die Axel</td></tr>"
                "<tr><td><b>Gen.</b></td><td>des Axels</td><td>der Axel</td></tr>"
                "<tr><td><b>Dat.</b></td><td>dem Axel</td><td>den Axeln</td></tr>"
                "<tr><td><b>Akk.</b></td><td>den Axel</td><td>die Axel</td></tr>"
                "</table>"),
            ("ℹ️ Zusätzliche Informationen (Beispiele etc.)",
                "<b>Definition:</b> von der Außenkante des linken Fußes vorwärts ausgeführter "
                "Sprung, bei dem der Läufer bzw. die Läuferin nach einer Umdrehung "
                "rückwärtslaufend mit der Außenkante des rechten Fußes wieder aufsetzt<br><br>"
                "<b>Herkunft:</b> nach dem norwegischen Eiskunstläufer Axel Paulsen<br><br>"
                "<b>Verwendungsbeispiel für ›Axel‹:</b> „Bis heute gilt der Axel als der "
                "schwierigste aller Grundsprünge.“"),
            ("🔗 Bedeutungsverwandte Wörter", "Doppelaxel, Dreifachaxel, Vierfachaxel"),
            ("🖼️ Illustration", "axel.jpg"),
        ])

    with st.expander("🏃 Пример 2: Verb — «abheben»"):
        artikel_tabelle([
            ("Stichwort", "abheben"),
            ("Übersetzung", "отрываться от льда"),
            ("Aussprache 🔊", "abheben.mp3"),
            ("📊 Grammatik / Form", "starkes Verb (hebt ab, hob ab, hat abgehoben), vi."),
            ("ℹ️ Zusätzliche Informationen (Beispiele etc.)",
                "<b>Definition:</b> sich in die Luft erheben<br><br>"
                "<b>Verwendungsbeispiel für ›abheben‹:</b> „Durch energische Kniestreckung "
                "heben Spitzenschritte vom Eis ab, werden zu Hüpfern oder gar kleinen "
                "Sprüngen.“"),
        ])

    with st.expander("↔️ Пример 3: Adverb — «auswärts»"):
        artikel_tabelle([
            ("Stichwort", "auswärts"),
            ("Übersetzung", "наружу, на наружном ребре"),
            ("Aussprache 🔊", "auswärts.mp3"),
            ("📊 Grammatik / Form", "Adverb"),
            ("ℹ️ Zusätzliche Informationen (Beispiele etc.)",
                "<b>Definition:</b> Lauf auf der Außenkante<br><br>"
                "<b>Verwendungsbeispiel für ›auswärts‹:</b> „Beim Dreierschritt vorwärts "
                "auswärts erfolgt der Einlauf Lva, linker Arm und linke Körperseite vorn.“"),
            ("🔗 Bedeutungsverwandte Wörter", "Außenkante"),
        ])

    with st.expander("3️⃣ Пример 4: Adjektiv — «dreifach»"):
        artikel_tabelle([
            ("Stichwort", "dreifach"),
            ("Übersetzung", "тройной (в три оборота)"),
            ("Aussprache 🔊", "dreifach.mp3"),
            ("📊 Grammatik / Form", "Adjektiv"),
            ("ℹ️ Zusätzliche Informationen (Beispiele etc.)",
                "<b>Definition:</b> mit 3 Umdrehungen<br><br>"
                "<b>Verwendungsbeispiel für ›dreifach‹:</b> „Wer den dreifachen Axel "
                "beherrscht, sollte auch Flughöhe и Drehfähigkeit zur Ausführung des "
                "vierfachen Toeloops haben.“"),
        ])

    with st.expander("✅ Пример 5: partizipiales Adjektiv — «gestanden»"):
        artikel_tabelle([
            ("Stichwort", "gestanden"),
            ("Übersetzung", "выстоянный, получившийся (прыжок)"),
            ("Aussprache 🔊", "gestanden.mp3"),
            ("📊 Grammatik / Form", "partizipiales Adjektiv, pp."),
            ("ℹ️ Zusätzliche Informationen (Beispiele etc.)",
                "<b>Definition:</b> die Landung auf einem Fuß durchgeführt ist<br><br>"
                "<b>Verwendungsbeispiel für ›gestanden‹:</b> „Nachdem ich den Vierfach-Lutz "
                "und den Vierfach-Flip gestanden und den Dreifach-Axel gemacht hatte – das "
                "waren die drei wichtigsten Elemente – habe ich beim Rittberger ein wenig "
                "die Konzentration verloren.“"),
        ])

    st.subheader("Используемые пометы")

    st.markdown("""
    | Помета | Значение | Примеры из словаря |
    | --- | --- | --- |
    | **Substantiv + Genus** | Существительное с указанием рода: maskulinum / femininum / neutrum | Axel *(maskulinum)*, Pirouette *(femininum)*, Kufentuch *(neutrum)* |
    | **starkes Verb** | Сильный глагол (с указанием форм: 3 л. ед. ч. / претерит / перфект) | abheben (hebt ab, hob ab, hat abgehoben), auslaufen, gleiten |
    | **schwaches Verb** | Слабый глагол | abrollen, landen, tippen |
    | **vi.** | Непереходный глагол (intransitiv) | abspringen, bremsen, stürzen |
    | **vt.** | Переходный глагол (transitiv) | ausführen, einnehmen, ausstrecken |
    | **vi./vt.** | Глагол, употребляемый в обоих значениях | beugen |
    | **trennbar** | Отделяемая приставка | durchführen |
    | **Adverb** | Наречие | auswärts, einwärts, rückwärts, vorwärts |
    | **Adjektiv** | Прилагательное | dreifach, doppelt, vierfach, einfach |
    | **partizipiales Adjektiv (pp.)** | Отглагольное прилагательное (причастие) | gestanden, getippt, gestreckt, gespreizt, unterrotiert |
    """)

    st.markdown(
        """
        <div style="text-align: justify; background-color: rgba(48, 126, 194, 0.08);
        border: 1px solid rgba(48, 126, 194, 0.4); border-radius: 10px;
        padding: 1rem 1.25rem;">
        ℹ️ Пометы отражают <b>реальную систему, использованную в словаре</b>: для существительных
        фиксируется род и полное склонение, для глаголов — тип спряжения (сильный/слабый),
        переходность и отделяемость приставки, для прилагательных — различие между
        «настоящими» прилагательными и отглагольными (pp.).
        </div>
        """,
        unsafe_allow_html=True,
    )
