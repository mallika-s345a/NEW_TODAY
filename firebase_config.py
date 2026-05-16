import streamlit as st
import pyrebase
from google import genai
st.title(" Fashion GPT")

st.write("Your AI Fashion Assistant")


if "messages" not in st.session_state:
    st.session_state.messages = []


x = st.chat_input("Ask fashion questions...")

if x:

   
    st.session_state.messages.append(("You", x))

    prompt = f"""
    You are Fashion GPT.

    Rules:
    Rules:
1. Answer only fashion-related questions.
2. If the question is unrelated, reply:
   "I only answer fashion-related questions."
3. Suggest outfits for occasions like parties, meetings, travel, weddings, and college.
4. Recommend matching colors, clothes, and fashion combinations.
5. Suggest accessories like jewellery, scarves, handbags, and footwear.
6. Recommend seasonal outfits for summer, winter, rainy, and festive seasons.
7. Suggest trendy clothing styles, sarees, and modern fashion designs.
8. Recommend suitable dupattas, chunni, scarves, and layering styles.
9. Keep answers short, stylish, and easy to understand.
10. Do not answer personal, technical, AI, coding, or general knowledge questions.
    User Query:
    {x}
    """
    r = c.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    answer = r.text

    
    data = {
        "question": x,
        "answer": answer
    }

    db.child("FashionGPT").push(data)

   
    st.session_state.messages.append(("Fashion GPT", answer))


for sender, msg in st.session_state.messages:

    with st.chat_message(sender):
        st.write(msg)
        import streamlit as st
        import pyrebase
        from google import genai


firebaseConfig = {
    "apiKey": "AIzaSyDnWM7_b4BnSIyVkpr8EGheySV1cAdDB08",
    "authDomain": "fashiongpt.firebaseapp.com",
    "databaseURL": "https://fashiongpt-1d4fd-default-rtdb.firebaseio.com",
    "projectId": "fashiongpt-1d4fd",
    "storageBucket": "fashiongpt-1d4fd.firebasestorage.app",
    "messagingSenderId": "900546796415",
    "appId": "81b87220ef83a78d0e984"
}

firebase = pyrebase.initialize_app(firebaseConfig)
db = firebase.database()


c = genai.Client(api_key="AIzaSyACWPcXaESdwmXaa80DXklLlMFDLLsACfw")
