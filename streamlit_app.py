import streamlit as st
import pandas as pd

@st.cache_data
def load_data():
    df = pd.read_excel("MorphoPilot_v0.1_review.xlsx")
    df["Word_lower"] = (
        df["Word"]
        .astype(str)
        .str.lower()
        .str.strip()
    )
    return df

df = load_data()

st.set_page_config(
    page_title="MorphoCheck",
    page_icon="🔎",
    layout="centered"
)

st.title("🔎 MorphoCheck")

st.caption(
    "A pilot tool for exploring Modern English morphological segmentation."
)

word = st.text_input(
    "Enter a word",
    placeholder="e.g. exceptional"
)

if word:
    query = word.lower().strip()

    result = df[df["Word_lower"] == query]

    if not result.empty:
        row = result.iloc[0]

        st.success("Word found in the pilot database")

        st.header(row["Word"])

        col1, col2, col3 = st.columns(3)

        col1.metric("POS", row["Broad_POS"])
        col2.metric("Morphemes", row["Nmorph"])

        st.subheader("MorphoLex Analysis")

        st.code(
            str(row["ParsedSegmentation_v1"]),
            language=None
        )

        st.write(
            "**Structure:**",
            row["Structural_Summary"]
        )

        with st.expander("Show original MorphoLex notation"):
            st.write(
                "**MorphoLexSegm:**",
                row["MorphoLexSegm"]
            )

        st.subheader("Reviewed Analysis")

        if (
            "Our_Segmentation" in df.columns
            and pd.notna(row["Our_Segmentation"])
            and str(row["Our_Segmentation"]).strip() != ""
        ):
            st.code(
                str(row["Our_Segmentation"]),
                language=None
            )

            if "Decision" in df.columns:
                st.write("**Decision:**", row["Decision"])

            if "Root_Type" in df.columns:
                st.write("**Root type:**", row["Root_Type"])

            if "Analysis_Level" in df.columns:
                st.write("**Analysis level:**", row["Analysis_Level"])

            if "Transparency" in df.columns:
                st.write("**Transparency:**", row["Transparency"])

            if (
                "Teaching_Recommendation" in df.columns
                and pd.notna(row["Teaching_Recommendation"])
            ):
                st.info(row["Teaching_Recommendation"])

            if (
                "Reference" in df.columns
                and pd.notna(row["Reference"])
            ):
                st.write("**Reference:**", row["Reference"])

        else:
            st.warning(
                "This entry has not yet been human-reviewed."
            )

    else:
        st.error(
            "This word is not currently available in the pilot database."
        )
