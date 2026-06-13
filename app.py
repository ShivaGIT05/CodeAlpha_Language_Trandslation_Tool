import streamlit as st
from deep_translator import GoogleTranslator
from deep_translator.constants import GOOGLE_LANGUAGES_TO_CODES

st.set_page_config(
    page_title="Language Translator",
    page_icon="🌍",
    layout="centered"
)

# Load all languages automatically
languages = GOOGLE_LANGUAGES_TO_CODES

language_names = sorted(
    [lang.title() for lang in languages.keys()]
)

st.title("🌍 Language Translation Tool")

text = st.text_area(
    "Enter Text"
)

source = st.selectbox(
    "Source Language",
    language_names,
    index=language_names.index("English")
)

target = st.selectbox(
    "Target Language",
    language_names,
    index=language_names.index("Telugu")
)

if st.button("Translate"):

    if not text.strip():

        st.warning(
            "Please enter text"
        )

    elif source == target:

        st.warning(
            "Choose different languages"
        )

    else:

        try:

            translated = GoogleTranslator(
                source=languages[source.lower()],
                target=languages[target.lower()]
            ).translate(text)

            st.success("Translated Text")

            st.text_area(
                "",
                translated,
                height=150
            )

        except Exception as e:

            st.error(
                f"Error: {e}"
            )