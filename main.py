import streamlit as st
from post_generator import generate_post
from few_shot import FewShotPosts

st.set_page_config(
    page_title="AI LinkedIn Post Generator",
    page_icon="🚀",
    layout="wide"
)

# CSS styling
st.markdown("""
<style>
.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    font-size: 18px;
    color: #b0b0b0;
    margin-bottom: 40px;
}
.result-box {
    padding: 22px;
    border-radius: 14px;
    background-color: #1E293B;
    color: white;
    font-size: 18px;
    line-height: 1.6;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title(" GenAI Tool")
    st.write("Generate LinkedIn-style posts using LLMs and prompt engineering.")

    st.markdown("### Tech Stack")
    st.write("""
    - Python
    - Streamlit
    - Groq API
    - LangChain
    - Prompt Engineering
    """)

    st.markdown("### Features")
    st.write("""
    - Topic selection
    - Custom topic input
    - Language selection
    - Post length control
    - Download generated post
    """)

# Header
st.markdown("<div class='main-title'> AI LinkedIn Post Generator</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Create professional LinkedIn posts using Generative AI</div>", unsafe_allow_html=True)

fs = FewShotPosts()
tags = fs.get_tags()

length_options = ["Short", "Medium", "Long"]
language_options = ["English", "Hinglish"]

# Input section
col1, col2, col3 = st.columns(3)

with col1:
    selected_tag = st.selectbox("Choose Topic", options=tags)

with col2:
    selected_length = st.selectbox("Choose Length", options=length_options)

with col3:
    selected_language = st.selectbox("Choose Language", options=language_options)

custom_topic = st.text_input("Or enter your own topic")

final_topic = custom_topic if custom_topic.strip() != "" else selected_tag

# Generate button center
colA, colB, colC = st.columns([1, 1, 1])

with colB:
    generate = st.button("✨ Generate Post", use_container_width=True)

if generate:
    with st.spinner("Generating your LinkedIn post..."):
        post = generate_post(selected_length, selected_language, final_topic)

    st.success("Post generated successfully!")

    st.markdown(f"""
    <div class='result-box'>
        {post}
    </div>
    """, unsafe_allow_html=True)

    st.download_button(
        label="Download Post",
        data=post,
        file_name="linkedin_post.txt",
        mime="text/plain"
    )