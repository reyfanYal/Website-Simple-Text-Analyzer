import streamlit as st

# Fungsi untuk membaca file CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Panggil fungsinya
local_css("style.css")

st.title("SIMPLE TEXT ANALYZER")
Kalimat = st.text_area("Input Text", height=100, placeholder="Masukkan Kalimat yang ingin kamu analisis!",)


if st.button("Mulai Analisis" , key="mulai"):
   
   if Kalimat:
       ##JUMLAH HURUF DENGAN SPASI
    JumlahSemua = len(Kalimat)

    ##JUMLAH HURUF TANPA SPASI
    JumlahHuruf = 0
    for karakter in Kalimat:
        if karakter.isalpha():
            JumlahHuruf +=1

    ##JUMLAH KATA 
    daftarKata = Kalimat.split()
    JumlahKata = len(daftarKata)

    ##HURUF KAPITAL DAN KECIL
    JumlahKapital = 0
    JumlahKecil = 0 
    for karakter in Kalimat:
        if karakter.isupper():
            JumlahKapital += 1
        elif karakter.islower():
            JumlahKecil += 1

    ##KATA YANG PALING SERING MUNCUL 
    from collections import Counter
    Kata = Kalimat.lower().split()
    HitunganKata = Counter(Kata)
    KataPaling = HitunganKata.most_common(1)

    st.info(f"Total Huruf dengan Spasi dan Tanda Baca adalah: {JumlahSemua}")
    st.info(f"Total Huruf tanpa Spasi dan Tanda Baca adalah: {JumlahHuruf}")
    st.info(f"Total kata dalam kalimatmu adalah: {JumlahKata}")
    st.info(f"Total huruf Kapital dalam kalimatmu adalah: {JumlahKapital}")
    st.info(f"kata yang paling sering muncul adalah: {KataPaling}")
   else:
      st.warning("Masukkan kalimat dahulu!")
