"""
TASK 2: Chatbot for FAQs
-------------------------
Yeh ek simple console-based FAQ chatbot hai jo cosine similarity
ka use karke user ke question ko sabse milte-julte FAQ se match karta hai.

Install karne ke liye apne computer ke terminal me likhein:
    pip install scikit-learn nltk

Phir is file ko run karein:
    python task2_chatbot.py
"""

import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# -----------------------------------------------------------------
# STEP 1: FAQ Data
# Yahan apne topic ke according questions aur answers daal sakte hain
# -----------------------------------------------------------------
faqs = {
    "What is your name?": "I am an FAQ chatbot built for an AI internship task.",
    "What can you do?": "I can answer frequently asked questions based on my knowledge base.",
    "How do I reset my password?": "Go to settings, click on 'Forgot Password', and follow the instructions sent to your email.",
    "What are your working hours?": "We are available from 9 AM to 6 PM, Monday to Saturday.",
    "How can I contact support?": "You can email us at support@example.com or call our helpline.",
    "Where are you located?": "We are an online service, so we don't have a physical office.",
    "Is there a mobile app available?": "Yes, our app is available on both Android and iOS.",
    "How do I create an account?": "Click on 'Sign Up', enter your details, and verify your email to create an account.",
    "What payment methods do you accept?": "We accept credit/debit cards, UPI, and net banking.",
    "Can I cancel my subscription anytime?": "Yes, you can cancel your subscription anytime from your account settings.",
}

questions = list(faqs.keys())
answers = list(faqs.values())


# -----------------------------------------------------------------
# STEP 2: Preprocessing function
# -----------------------------------------------------------------
def preprocess(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    return text.strip()


preprocessed_questions = [preprocess(q) for q in questions]

# -----------------------------------------------------------------
# STEP 3: Build TF-IDF vectorizer on FAQ questions
# -----------------------------------------------------------------
vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(preprocessed_questions)


# -----------------------------------------------------------------
# STEP 4: Match user question to best FAQ using cosine similarity
# -----------------------------------------------------------------
def get_best_answer(user_question, threshold=0.3):
    user_question_clean = preprocess(user_question)
    user_vector = vectorizer.transform([user_question_clean])

    similarities = cosine_similarity(user_vector, question_vectors)[0]
    best_match_index = similarities.argmax()
    best_score = similarities[best_match_index]

    if best_score < threshold:
        return "Sorry, I don't have an answer for that. Please contact support for more help."

    return answers[best_match_index]


# -----------------------------------------------------------------
# STEP 5: Simple chat loop
# -----------------------------------------------------------------
def main():
    print("=" * 50)
    print("   FAQ CHATBOT")
    print("=" * 50)
    print("Ask me a question! Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            print("Bot: Goodbye!")
            break

        response = get_best_answer(user_input)
        print(f"Bot: {response}\n")


if __name__ == "__main__":
    main()
