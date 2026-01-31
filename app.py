import streamlit as st
import nltk
import os
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

# --------- NLTK SETUP (IMPORTANT) ----------
nltk_data_path = os.path.join(os.path.expanduser("~"), "nltk_data")
nltk.data.path.append(nltk_data_path)

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
# -------------------------------------------

# FAQ Data
faqs = {
    "What is the last date for admission?": 
        "The last date for admission is 30th June.",

    "What documents are required?": 
        "You need marksheets, ID proof, and passport size photos.",

    "Is hostel facility available?": 
        "Yes, hostel facility is available for both boys and girls.",

    "What is the fee structure?": 
        "The annual fee is 50,000 rupees.",

    "Is there any entrance exam?": 
        "Yes, an entrance exam is required for admission."
}

stop_words = set(stopwords.words('english'))

# Preprocessing function
def preprocess(text):
    tokens = word_tokenize(text.lower())
    tokens = [word for word in tokens if word.isalnum() and word not in stop_words]
    return set(tokens)

# Matching function
def get_response(user_question):
    user_tokens = preprocess(user_question)
    best_match = None
    max_score = 0

    for question in faqs:
        question_tokens = preprocess(question)
        score = len(user_tokens.intersection(question_tokens))

        if score > max_score:
            max_score = score
            best_match = question

    if best_match and max_score > 1:
        return faqs[best_match]
    else:
        return "Sorry, I could not understand your question."

# ---------------- STREAMLIT UI ----------------

st.title("🤖 College Admission FAQ Chatbot")
st.write("Ask any question related to college admission")

user_input = st.text_input("You:")

if st.button("Ask"):
    if user_input:
        answer = get_response(user_input)
        st.success("Bot: " + answer)
    else:
        st.warning("Please type a question")