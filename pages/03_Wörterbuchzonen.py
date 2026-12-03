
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
    Diese Seite zeigt, wie ein Wörterbuchartikel aufgebaut ist, welche Zonen
    er enthält und welche Markierungen im Wörterbuch verwendet werden.
    Alle Beispiele stammen direkt aus der Datenbasis des Wörterbuchs.
    """
)

tab_de, tab_ru = st.tabs(["🇩🇪 Deutsch", "🇷🇺 Русский"])

# ===============================================================
# НЕМЕЦКАЯ ВЕРСИЯ (первая)
# ===============================================================
with tab_de:

    st.subheader("Struktur eines Wörterbuchartikels (Zonen)")

    st.markdown("""
    Jeder Wörterbuchartikel folgt einem einheitlichen Schema aus einer Abfolge
    von **Wörterbuchzonen**: Stichwort, Übersetzung, Aussprache 🔊, 📊 Grammatik / Form,
    ℹ️ Zusätzliche Informationen (Beispiele etc.), 🔗 Bedeutungsverwandte Wörter und
    Illustration. Die Zusammensetzung hängt von der Wortart ab: Bei Substantiven enthält
    der Block **📊 Grammatik / Form** die vollständige Tabelle der Wortbildung (Kasus,
    Sing., Pl.), bei Verben die drei Stammformen. Die Zonen **Definition**, **Herkunft**
    und **Verwendungsbeispiel für ›…‹** sind im Block **ℹ️ Zusätzliche Informationen
    (Beispiele etc.)** zusammengefasst — jede Rubrik beginnt in einer eigenen Zeile.
    """)

    with st.expander("🧊 Beispiel 1: Substantiv — „Axel“", expanded=True):
        st.markdown("""
        | Zone | Inhalt im Artikel „Axel“ |
        | --- | --- |
        | **Stichwort** | Axel, der |
        | **Übersetzung** | аксель |
        | **Aussprache** 🔊 | 🔊 axel.mp3 |
        """)

        st.markdown("""
        📊 **Grammatik / Form**

        der Axel: Substantiv (Maskulinum)
        """)

        st.markdown("""
        | Kasus | Sing. | Pl. |
        | --- | --- | --- |
        | **Nom.** | der Axel | die Axel |
        | **Gen.** | des Axels | der Axel |
        | **Dat.** | dem Axel | den Axeln |
        | **Akk.** | den Axel | die Axel |
        """)

        st.markdown("""
        ℹ️ **Zusätzliche Informationen (Beispiele etc.)**

        **Definition:** von der Außenkante des linken Fußes vorwärts ausgeführter Sprung,
        bei dem der Läufer bzw. die Läuferin nach einer Umdrehung rückwärtslaufend mit der
        Außenkante des rechten Fußes wieder aufsetzt

        **Herkunft:** nach dem norwegischen Eiskunstläufer Axel Paulsen

        **Verwendungsbeispiel für ›Axel‹:** „Bis heute gilt der Axel als der schwierigste
        aller Grundsprünge.“
        """)

        st.markdown("""
        | Zone | Inhalt im Artikel „Axel“ |
        | --- | --- |
        | **🔗 Bedeutungsverwandte Wörter** | Doppelaxel, Dreifachaxel, Vierfachaxel |
        | **🖼️ Illustration** | axel.jpg |
        """)

    with st.expander("🏃 Beispiel 2: Verb — „abheben“"):
        st.markdown("""
        | Zone | Inhalt im Artikel „abheben“ |
        | --- | --- |
        | **Stichwort** | abheben |
        | **Übersetzung** | отрываться от льда |
        | **Aussprache** 🔊 | 🔊 abheben.mp3 |
        """)

        st.markdown("""
        📊 **Grammatik / Form**

        starkes Verb (hebt ab, hob ab, hat abgehoben), vi.
        """)

        st.markdown("""
        ℹ️ **Zusätzliche Informationen (Beispiele etc.)**

        **Definition:** sich in die Luft erheben

        **Verwendungsbeispiel für ›abheben‹:** „Durch energische Kniestreckung heben
        Spitzenschritte vom Eis ab, werden zu Hüpfern oder gar kleinen Sprüngen.“
        """)

    with st.expander("↔️ Beispiel 3: Adverb — „auswärts“"):
        st.markdown("""
        | Zone | Inhalt im Artikel „auswärts“ |
        | --- | --- |
        | **Stichwort** | auswärts |
        | **Übersetzung** | наружу, на наружном ребре |
        | **Aussprache** 🔊 | 🔊 auswärts.mp3 |
        """)

        st.markdown("""
        📊 **Grammatik / Form**

        Adverb
        """)

        st.markdown("""
        ℹ️ **Zusätzliche Informationen (Beispiele etc.)**

        **Definition:** Lauf auf der Außenkante

        **Verwendungsbeispiel für ›auswärts‹:** „Beim Dreierschritt vorwärts auswärts
        erfolgt der Einlauf Lva, linker Arm und linke Körperseite vorn.“
        """)

        st.markdown("""
        | Zone | Inhalt im Artikel „auswärts“ |
        | --- | --- |
        | **🔗 Bedeutungsverwandte Wörter** | Außenkante |
        """)

    with st.expander("3️⃣ Beispiel 4: Adjektiv — „dreifach“"):
        st.markdown("""
        | Zone | Inhalt im Artikel „dreifach“ |
        | --- | --- |
        | **Stichwort** | dreifach |
        | **Übersetzung** | тройной, в три оборота |
        | **Aussprache** 🔊 | 🔊 dreifach.mp3 |
        """)

        st.markdown("""
        📊 **Grammatik / Form**

        Adjektiv
        """)

        st.markdown("""
        ℹ️ **Zusätzliche Informationen (Beispiele etc.)**

        **Definition:** mit 3 Umdrehungen

        **Verwendungsbeispiel für ›dreifach‹:** „Wer den dreifachen Axel beherrscht,
        sollte auch Flughöhe und Drehfähigkeit zur Ausführung des vierfachen Toeloops
        haben.“
        """)

    with st.expander("✅ Beispiel 5: partizipiales Adjektiv — „gestanden“"):
        st.markdown("""
        | Zone | Inhalt im Artikel „gestanden“ |
        | --- | --- |
        | **Stichwort** | gestanden |
        | **Übersetzung** | выстоянный, получившийся (прыжок) |
        | **Aussprache** 🔊 | 🔊 gestanden.mp3 |
        """)

        st.markdown("""
        📊 **Grammatik / Form**

        partizipiales Adjektiv, pp.
        """)

        st.markdown("""
        ℹ️ **Zusätzliche Informationen (Beispiele etc.)**

        **Definition:** die Landung auf einem Fuß durchgeführt ist

        **Verwendungsbeispiel für ›gestanden‹:** „Nachdem ich den Vierfach-Lutz und den
        Vierfach-Flip gestanden und den Dreifach-Axel gemacht hatte – das waren die drei
        wichtigsten Elemente – habe ich beim Rittberger ein wenig die Konzentration
        verloren.“
        """)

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

    st.info(
        "ℹ️ Die Markierungen bilden das **tatsächliche System des Wörterbuchs** ab: "
        "bei Substantiven werden Genus und vollständige Deklination erfasst, bei Verben "
        "der Konjugationstyp (stark/schwach), Transitivität und trennbare Präfixe, "
        "bei Adjektiven der Unterschied zwischen eigentlichen Adjektiven und deverbaliven "
        "Bildungen (pp.)."
    )

# ===============================================================
# РУССКАЯ ВЕРСИЯ (вторая)
# ===============================================================
with tab_ru:

    st.subheader("Структура словарной статьи (зоны)")

    st.markdown("""
    Каждая словарная статья построена по единой схеме — из последовательности
    **словарных зон**: Stichwort, Übersetzung, Aussprache 🔊, 📊 Grammatik / Form,
    ℹ️ Zusätzliche Informationen (Beispiele etc.), 🔗 Bedeutungsverwandte Wörter и
    Illustration. Состав зон зависит от части речи: у существительных блок
    **📊 Grammatik / Form** содержит полную таблицу словоизменения (Kasus, Sing.,
    Pl.), у глаголов — три основные формы. Зоны **Definition**, **Herkunft** и
    **Verwendungsbeispiel für ›…‹** объединены в блок **ℹ️ Zusätzliche Informationen
    (Beispiele etc.)** — каждая рубрика начинается с новой строки.
    """)

    with st.expander("🧊 Пример 1: Substantiv — «Axel»", expanded=True):
        st.markdown("""
        | Зона | Содержание в статье «Axel» |
        | --- | --- |
        | **Stichwort** | Axel, der |
        | **Übersetzung** | аксель |
        | **Aussprache** 🔊 | 🔊 axel.mp3 |
        """)

        st.markdown("""
        📊 **Grammatik / Form**

        der Axel: Substantiv (Maskulinum)
        """)

        st.markdown("""
        | Kasus | Sing. | Pl. |
        | --- | --- | --- |
        | **Nom.** | der Axel | die Axel |
        | **Gen.** | des Axels | der Axel |
        | **Dat.** | dem Axel | den Axeln |
        | **Akk.** | den Axel | die Axel |
        """)

        st.markdown("""
        ℹ️ **Zusätzliche Informationen (Beispiele etc.)**

        **Definition:** von der Außenkante des linken Fußes vorwärts ausgeführter Sprung,
        bei dem der Läufer bzw. die Läuferin nach einer Umdrehung rückwärtslaufend mit der
        Außenkante des rechten Fußes wieder aufsetzt

        **Herkunft:** nach dem norwegischen Eiskunstläufer Axel Paulsen

        **Verwendungsbeispiel für ›Axel‹:** „Bis heute gilt der Axel als der schwierigste
        aller Grundsprünge.“
        """)

        st.markdown("""
        | Зона | Содержание в статье «Axel» |
        | --- | --- |
        | **🔗 Bedeutungsverwandte Wörter** | Doppelaxel, Dreifachaxel, Vierfachaxel |
        | **🖼️ Illustration** | axel.jpg |
        """)

    with st.expander("🏃 Пример 2: Verb — «abheben»"):
        st.markdown("""
        | Зона | Содержание в статье «abheben» |
        | --- | --- |
        | **Stichwort** | abheben |
        | **Übersetzung** | отрываться от льда |
        | **Aussprache** 🔊 | 🔊 abheben.mp3 |
        """)

        st.markdown("""
        📊 **Grammatik / Form**

        starkes Verb (hebt ab, hob ab, hat abgehoben), vi.
        """)

        st.markdown("""
        ℹ️ **Zusätzliche Informationen (Beispiele etc.)**

        **Definition:** sich in die Luft erheben

        **Verwendungsbeispiel für ›abheben‹:** „Durch energische Kniestreckung heben
        Spitzenschritte vom Eis ab, werden zu Hüpfern oder gar kleinen Sprüngen.“
        """)

    with st.expander("↔️ Пример 3: Adverb — «auswärts»"):
        st.markdown("""
        | Зона | Содержание в статье «auswärts» |
        | --- | --- |
        | **Stichwort** | auswärts |
        | **Übersetzung** | наружу, на наружном ребре |
        | **Aussprache** 🔊 | 🔊 auswärts.mp3 |
        """)

        st.markdown("""
        📊 **Grammatik / Form**

        Adverb
        """)

        st.markdown("""
        ℹ️ **Zusätzliche Informationen (Beispiele etc.)**

        **Definition:** Lauf auf der Außenkante

        **Verwendungsbeispiel für ›auswärts‹:** „Beim Dreierschritt vorwärts auswärts
        erfolgt der Einlauf Lva, linker Arm и linke Körperseite vorn.“
        """)

        st.markdown("""
        | Зона | Содержание в статье «auswärts» |
        | --- | --- |
        | **🔗 Bedeutungsverwandte Wörter** | Außenkante |
        """)

    with st.expander("3️⃣ Пример 4: Adjektiv — «dreifach»"):
        st.markdown("""
        | Зона | Содержание в статье «dreifach» |
        | --- | --- |
        | **Stichwort** | dreifach |
        | **Übersetzung** | тройной (в три оборота) |
        | **Aussprache** 🔊 | 🔊 dreifach.mp3 |
        """)

        st.markdown("""
        📊 **Grammatik / Form**

        Adjektiv
        """)

        st.markdown("""
        ℹ️ **Zusätzliche Informationen (Beispiele etc.)**

        **Definition:** mit 3 Umdrehungen

        **Verwendungsbeispiel für ›dreifach‹:** „Wer den dreifachen Axel beherrscht,
        sollte auch Flughöhe und Drehfähigkeit zur Ausführung des vierfachen Toeloops
        haben.“
        """)

    with st.expander("✅ Пример 5: partizipiales Adjektiv — «gestanden»"):
        st.markdown("""
        | Зона | Содержание в статье «gestanden» |
        | --- | --- |
        | **Stichwort** | gestanden |
        | **Übersetzung** | выстоянный, получившийся (прыжок) |
        | **Aussprache** 🔊 | 🔊 gestanden.mp3 |
        """)

        st.markdown("""
        📊 **Grammatik / Form**

        partizipiales Adjektiv, pp.
        """)

        st.markdown("""
        ℹ️ **Zusätzliche Informationen (Beispiele etc.)**

        **Definition:** die Landung auf einem Fuß durchgeführt ist

        **Verwendungsbeispiel für ›gestanden‹:** „Nachdem ich den Vierfach-Lutz und den
        Vierfach-Flip gestanden und den Dreifach-Axel gemacht hatte – das waren die drei
        wichtigsten Elemente – habe ich beim Rittberger ein wenig die Konzentration
        verloren.“
        """)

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

    st.info(
        "ℹ️ Пометы отражают **реальную систему, использованную в словаре**: для существительных "
        "фиксируется род и полное склонение, для глаголов — тип спряжения (сильный/слабый), "
        "переходность и отделяемость приставки, для прилагательных — различие между "
        "«настоящими» прилагательными и отглагольными (pp.)."
    )
