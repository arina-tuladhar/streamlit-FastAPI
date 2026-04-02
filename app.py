import streamlit as st
import requests

st.set_page_config(
    page_title="First streamlit app"
)
st.write("Hello World!")
st.markdown("<h1>HI!!!!!</h1>", unsafe_allow_html=True)

st.markdown('''
<style>
     button{
            color:white;
            background: purple;
            border:1px solid #CCC;
            border-radius: 10px;
            padding: 10px;
            width:100px;
            box-shadow: 2px 2px 5px white;
            }
</style>
<button>Click</button>
''', unsafe_allow_html=True)

name = st.text_input("Enter your name:")
age = st.number_input("Enter your age:", min_value=0, max_value=150, value=25)
# <label>Enter your age:</label>
# <input type="number" min="0" max="150" value="25">

st.markdown("---")
if st.button("Submit"):
    # st.write("Successfully submitted!")
    # st.success("submitted successfully!")
    # st.error("An error occurred while submitting the form.")
    st.warning("Please check your input and try again.")

r = requests.get('http://127.0.0.1:8000/items')
# if r.status_code == 200:
#     items = r.json()
#     st.write(items)

for item in r.json():
    st.write(item["name"])