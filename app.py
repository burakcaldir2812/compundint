import streamlit as st
import pandas as pd

# Sayfa Ayarları
st.set_page_config(page_title="Faiz Hesaplayıcı", page_icon="💰")

# Başlık
st.title("💰 Bileşik Faiz Hesaplayıcı")
st.write("Yatırımlarının gelecekte ne kadar edeceğini hesapla.")

# --- Girdiler (Slider ve Kutucuklar) ---
st.sidebar.header("Ayarlar")

baslangic_parasi = st.number_input("Başlangıç Parası (TL)", value=10000, step=1000)
aylik_ekleme = st.number_input("Her Ay Eklenecek Tutar (TL)", value=2000, step=500)
faiz_orani = st.slider("Yıllık Tahmini Faiz/Getiri (%)", min_value=1, max_value=100, value=30)
yil = st.slider("Kaç Yıl Sürecek?", min_value=1, max_value=40, value=10)

# --- Hesaplama Motoru ---
birikim = baslangic_parasi
liste = []
yillar = []

for i in range(1, yil + 1):
    # Her yıl için 12 ay boyunca faiz ve ekleme yapıyoruz
    for ay in range(12):
        birikim += aylik_ekleme # Ay başında parayı ekle
        birikim *= (1 + (faiz_orani / 100) / 12) # Aylık faizi işlet
    
    liste.append(birikim)
    yillar.append(f"{i}. Yıl")

# --- Sonuçları Gösterme ---
st.subheader("Sonuçlar")

# Büyük puntolarla sonucu yaz
st.metric(label=f"{yil} Yıl Sonunda Toplam Para", value=f"₺{int(birikim):,}")

# Veriyi tabloya çevirip grafik çiz
df = pd.DataFrame(liste, index=yillar, columns=["Toplam Birikim"])
st.line_chart(df)

# Detaylı tabloyu göster (isteğe bağlı açılır kapanır menü)
with st.expander("Yıllara Göre Detaylı Tabloyu Gör"):
    st.write(df)
