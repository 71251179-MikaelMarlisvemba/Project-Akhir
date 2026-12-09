from google import genai
import streamlit as st
from manhwa import cari_manhwa

def rekomendasi(data):
    key = st.secrets["supabase"]["GEMINI_API_KEY"]

    client = genai.Client(api_key=key)
    manhwa = cari_manhwa()
    
    excluded_titles = ", ".join(data.keys())

    prompt = f"""
        ## Tugas
        Berikan TEPAT 5 rekomendasi manhwa baru yang sesuai dengan selera pengguna,
        dengan memprioritaskan genre yang paling sering muncul di atas dan kemiripan
        tema/gaya cerita dengan {data}.
        
        output tanpa penjelasan dan hanya judul English:
            Rekomendasi untuk Anda:
            
            1. .....
            2. .....

        ## Aturan wajib
        1. Setiap manhwa HARUS ada di AniList (type: MANGA, country of origin: South Korea).
        2. Tulis judul PERSIS seperti yang tertulis di AniList (ejaan, huruf besar/kecil,
        tanda baca). Gunakan judul romaji atau English sesuai yang tampil di AniList. Validasi judul harus ada di {manhwa}
        3. JANGAN merekomendasikan judul yang sudah ada di {excluded_titles},
        termasuk spin-off atau sekuel yang judulnya sudah ada di daftar.
        4. Jangan mengarang judul. Jika kamu tidak yakin sebuah judul ada di AniList misal The Beginning After The End tidak ada karena bukan Origin South Korea,
        pilih judul lain yang kamu yakini.
        5. Tidak boleh ada judul duplikat dalam 5 rekomendasi.
    """
        
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt
    )
    
    if interaction:
        return interaction.output_text
    else: 
        return st.error("Gagal, coba lagi nanti!")
