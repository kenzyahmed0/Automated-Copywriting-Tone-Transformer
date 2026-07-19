import streamlit as st
from generator import generate_copy

# Page Settings
st.set_page_config(
    page_title="AI Copywriter",
    page_icon="✍️",
    layout="centered"
)

# Sidebar
with st.sidebar:
    st.header("⚙️ Model Settings")

    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=2.0,
        value=0.7,
        step=0.1
    )

    top_p = st.slider(
        "Top P",
        min_value=0.0,
        max_value=1.0,
        value=1.0,
        step=0.1
    )

    st.markdown("---")
    st.info(
        "Adjust Temperature and Top P to control the creativity of the generated text."
    )

# Main Page
st.title("✍️ Automated Copywriting & Tone Transformer")
st.write(
    "Generate professional marketing copy tailored to different platforms using AI."
)

product = st.text_input("📦 Product Name")

description = st.text_area(
    "📝 Product Description",
    height=150
)

platform = st.selectbox(
    "🌐 Platform",
    ["Instagram", "LinkedIn", "Email"]
)

tone = st.selectbox(
    "🎭 Tone",
    [
        "Professional",
        "Friendly",
        "Luxury",
        "Funny",
        "Persuasive"
    ]
)

generate = st.button(
    "✨ Generate Copy",
    use_container_width=True
)

if generate:

    if product.strip() == "" or description.strip() == "":
        st.error("Please enter both Product Name and Product Description.")

    else:

        with st.spinner("Generating marketing copy..."):

            result = generate_copy(
                product,
                description,
                platform,
                tone,
                temperature,
                top_p
            )

        st.success("Marketing copy generated successfully!")

        st.subheader("📄 Generated Copy")

        st.text_area(
            "Output",
            value=result,
            height=250
        )

        st.download_button(
            label="📥 Download Copy",
            data=result,
            file_name="marketing_copy.txt",
            mime="text/plain"
        )