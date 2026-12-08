from google import genai
import streamlit as st

def rekomendasi(data):
    key = st.secrets["supabase"]["GEMINI_API_KEY"]

    client = genai.Client(api_key=key)
    
    excluded_titles = ", ".join(data.keys())

    prompt = f"""
    Berdasarkan data manhwa dan genre berikut:

    {data}

    Berikan tepat 5 rekomendasi judul manhwa yang cocok dengan genre yang paling sering muncul di daftar dan tema data di atas.
    output :
    
        Rekomendasi untuk Anda :
        1. .....
        2. ....

    Syarat mutlak:
    - Semua 5 judul harus manhwa asli Korea Selatan (bukan manga Jepang atau manhua Tiongkok, dan bukan judul non-KR seperti The Beginning After the End) https://anilist.co/search/manga?country%20of%20origin=KR.
    - Semua 5 judul harus ada di katalog AniList untuk asal negara Korea Selatan (KR) dan judulnya harus sama dengan judul English di Anilist bukan Synonim.
    - Dilarang menyertakan judul dari daftar ini: {excluded_titles} dan jika judul mirip.
    - Output HANYA berupa 5 baris judul saja (boleh bernomor 1-5), tanpa teks pembuka, tanpa penjelasan, tanpa tanda kutip, dan tanpa penutup.
    """
        
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt
    )
    
    if interaction:
        return interaction.output_text
    else: 
        return st.error("Gagal, coba lagi nanti!")
