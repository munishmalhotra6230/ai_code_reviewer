import streamlit as st
from reviewer.code_reviewer import review_code

st.set_page_config(
    page_title="CodeLens — AI Code Reviewer",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 CodeLens")
st.markdown("**AI Powered Code Reviewer — Find bugs, security issues, and improvements instantly**")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📝 Your Code")
    
    language = st.selectbox("Language", [
        "Python", "JavaScript", "Java", "C++", "TypeScript", "Go", "Rust"
    ])
    
    code = st.text_area(
        "Paste your code here",
        height=400,
        placeholder="def hello():\n    print('Hello World')"
    )
    
    review_btn = st.button("🔍 Review Code", use_container_width=True)

with col2:
    st.subheader("🤖 AI Review")
    
    if review_btn:
        if not code:
            st.error("Please paste some code first")
        else:
            with st.spinner("Analyzing your code..."):
                result = review_code(code, language.lower())
            
            st.success("Review Complete!")
            st.markdown(result)
    else:
        st.info("Paste your code on the left and click Review")