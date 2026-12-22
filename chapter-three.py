import streamlit as st

st.title("Chai taste poll")

col1, col2 = st.columns(2)

with col1:
    pass
    st.header("Masala Chai")
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcST07p4pQWbQgtmgtKOWLfORc8lzdF5e9yVTXT6Qo8mtA0ZkYGQzxbxmqqeU2-We8nQMYtn85gBtogJEtIOzHvluEc6O9kJhUL0s8XAatpG&s=10", 
width=100)
 # height=200) # height is not a parameter
    vote1 = st.button("Vote Masala Chai")
with col2:
    pass
    st.header("Adrak Chai")
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR5GezT7Q58zoalDEGE_0cIFvAxDgnTm3wtlYFXab-5p-8aRryJ9aaP4F4v1EZ0tthIiPdMscK_8_JHqhKlW4P0-_NeHgI3m4uOtUL4pUP-EA&s=10"
             ,width = 100)
     # height=200) # height is not a parameter
    vote2 = st.button("Vote Adrak Chai")

if vote1:
    st.success("Thanks for voting masala chai")
elif vote2:
    st.success("Thanks for voting Adrak Chai")

name = st.sidebar.text_input("Enter your name")
tea = st.sidebar.selectbox("Choose your chai", ["Masala", "Kesar","Adrak"])

st.write(f"Welcome {name} and your {tea} chai is getting ready")

with st.expander("Show Chai Making Instructions"):
    st.write("""
    1. Boil Water with tea levaes
    2. Add milk and spices
    3. Serve hot
 """)

st.markdown('### Welcome to Chai App')
st.markdown('> Blockquote ')
