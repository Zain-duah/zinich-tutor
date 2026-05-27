import os
import base64
import io
import streamlit as st
from groq import Groq

api_key = os.environ.get("GROQ_API_KEY")
if not api_key:
    st.error("GROQ_API_KEY is not set.")
    st.stop()

client = Groq(api_key=api_key)

st.title("Zinich LM Assistant")
st.caption("For Ghanaian SHS Syllabus")
st.write("Ask any question based on the new GES syllabus!")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if message.get("image"):
            img_bytes = base64.b64decode(message["image"])
            st.image(io.BytesIO(img_bytes), width=300)
        st.markdown(message["content"])

st.markdown("#### Attach an image (optional)")
img_source = st.radio("Image source", ["Upload a file", "Use camera"], horizontal=True)

image_data = None
image_mime = "image/jpeg"

if img_source == "Upload a file":
    uploaded = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png", "webp"])
    if uploaded:
        raw = uploaded.read()
        image_data = base64.b64encode(raw).decode("utf-8")
        image_mime = uploaded.type or "image/jpeg"
        st.image(io.BytesIO(raw), width=250, caption="Attached image")
else:
    camera_photo = st.camera_input("Take a photo")
    if camera_photo:
        raw = camera_photo.read()
        image_data = base64.b64encode(raw).decode("utf-8")

user_question = st.chat_input("Type your question here...")

if user_question:
    st.session_state.messages.append({
        "role": "user",
        "content": user_question,
        "image": image_data,
    })
    with st.chat_message("user"):
        if image_data:
            img_bytes = base64.b64decode(image_data)
            st.image(io.BytesIO(img_bytes), width=300)
        st.markdown(user_question)

    def build_api_messages():
        api_msgs = [{"role": "system", "content": "You are a helpful Ghanaian SHS tutor helping students with the new GES syllabus. When the student shares an image, analyze it carefully and answer their question."}]
        for m in st.session_state.messages:
            if m.get("image"):
                api_msgs.append({"role": m["role"], "content": [{"type": "image_url", "image_url": {"url": f"data:{image_mime};base64,{m['image']}"}}, {"type": "text", "text": m["content"]}]})
            else:
                api_msgs.append({"role": m["role"], "content": m["content"]})
        return api_msgs

    response = None
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                chat_completion = client.chat.completions.create(
                    messages=build_api_messages(),
                    model="meta-llama/llama-4-scout-17b-16e-instruct",
                )
                response = chat_completion.choices[0].message.content
            except Exception as e:
                st.error(f"Something went wrong: {e}")
        if response:
            st.markdown(response)

    if response:
        st.session_state.messages.append({"role": "assistant", "content": response})
