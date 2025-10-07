import streamlit as st
import requests

st.title("Dog CEO API ")
st.write("imagenes de perros con una API publica ")

def get_random_dog():
    response = requests.get("https://dog.ceo/api/breeds/image/random")
    return response.json()["message"]

img_url = get_random_dog()
image_placeholder = st.image(img_url, caption="Imagen aleatoria", width="stretch")

if st.button("Mostrar otro"):
    new_img = get_random_dog()
    image_placeholder.image(new_img, caption="Imagen aleatoria", width="stretch")


