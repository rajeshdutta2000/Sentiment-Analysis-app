import streamlit as st
from transformers import pipeline

# Initialize the sentiment-analysis pipeline
@st.cache_resource
def load_pipeline():
    return pipeline("sentiment-analysis")

sentiment = load_pipeline()

st.title("Sentiment Analysis Web App")
st.write("Enter a sentence or paragraph below and click Analyze to see if it's Positive or Negative!")

user_input = st.text_area("Text to analyze:", height=120)

if st.button("Analyze"):
    if user_input.strip():
        result = sentiment(user_input)[0]
        st.success(f"Sentiment: {result['label']} (Confidence: {result['score']:.2f})")
    else:
        st.warning("Please enter some text above.")
