import streamlit as st
import json

st.set_page_config(page_title="ICSE Computer Applications Companion", layout="wide")

st.title("💻 ICSE Computer Applications Companion")
st.write("Study Notes • MCQs • Programs — All in One Place")

# --- Helper to load JSON ---
def load_json(file):
    with open(file, "r", encoding="utf-8") as f:
        return json.load(f)

chapters = load_json("data/chapters.json")
mcqs = load_json("data/mcqs.json")
programs = load_json("data/programs.json")

# Sidebar navigation
menu = st.sidebar.selectbox("📚 Choose a Section", ["Study Notes", "MCQs", "Programs"])
chapter_names = [ch["title"] for ch in chapters]
chapter = st.sidebar.selectbox("📖 Select Chapter", chapter_names)

# Display based on menu
if menu == "Study Notes":
    selected = next((ch for ch in chapters if ch["title"] == chapter), None)
    if selected:
        st.header(selected["title"])
        st.markdown(selected["content"])

elif menu == "MCQs":
    selected_mcqs = [m for m in mcqs if m["chapter"] == chapter]
    st.header(f"MCQs - {chapter}")
    for i, q in enumerate(selected_mcqs):
        st.markdown(f"**Q{i+1}. {q['question']}**")
        choice = st.radio("Choose:", q["options"], key=i)
        if st.button(f"Check {i+1}", key=f"btn{i}"):
            if choice == q["answer"]:
                st.success("✅ Correct!")
            else:
                st.error(f"❌ Wrong. Correct: {q['answer']}")
            st.info(q["explanation"])

elif menu == "Programs":
    selected_programs = [p for p in programs if p["chapter"] == chapter]
    st.header(f"💻 Java Programs — {chapter}")
    for p in selected_programs:
        st.subheader(p["title"])
        st.code(p["code"], language="java")
        if "output" in p:
            st.text(f"Output:\n{p['output']}")
