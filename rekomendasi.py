from google import genai
import streamlit as st

def rekomendasi(data):
    key = st.secrets["supabase"]["GEMINI_API_KEY"]

    client = genai.Client(api_key=key)
        
    interaction = client.interactions.create(
        model="gemini-3.6-flash",
        input=f"Berdasarkan variabel {data} berikan rekomendasi 5 manhwa yang genrenya mirip dan pastikan manhwa tersebut tersedia di website https://anilist.co/search/anime?country%20of%20origin=KR&source%20material=MANGA dan cek ketersediaan contohnya The Beginning After The End tidak ada dalam website. Format : Rekomendasi untuk Anda : 1. Judul saja tanpa penjelasan"
    )
    
    if interaction:
        return interaction.output_text
    else: 
        return st.error("Gagal, coba lagi nanti!")