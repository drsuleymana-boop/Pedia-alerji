import streamlit as st

# Sayfa Yapılandırması
st.set_page_config(page_title="Pedia-Alerji Dijital Model", layout="wide", page_icon="⚕️")

# Başlık ve Akademik Kimlik
st.title("⚕️ Pedia-Alerji: Bütüncül Dijital Sağlık Modeli")
st.markdown(f"**Proje Yürütücüsü:** Doç. Dr. Ayşe Süleyman - İstanbul Tıp Fakültesi (Çapa)")
st.markdown("---")

# Sol Menü - Navigasyon
st.sidebar.header("📋 Klinik Modüller")
modul = st.sidebar.radio("Değerlendirme Alanı Seçin:", 
                         ["Ek Gıda & Besin Alerjisi", "Astım & IOS İzlemi", "Atopik Dermatit (Egama)", "Anafilaksi Acil Eylem"])

# --- MODÜL 1: EK GIDA VE BESİN ALERJİSİ ---
if modul == "Ek Gıda & Besin Alerjisi":
    st.header("🍼 Ek Gıda ve Besin Alerjisi Yönetimi")
    col1, col2 = st.columns(2)
    
    with col1:
        ay = st.slider("Bebek kaç aylık?", 0, 24, 6)
        belirti = st.multiselect("Gıda sonrası belirtiler:", ["Döküntü", "Kusma", "Kaka kanlı/mukuslu", "Hışıltı"])
    
    with col2:
        st.info("**Klinik Rehber:** 4-6 ay arası 'Kritik Pencere'dir.")
        if ay >= 4 and ay <= 6:
            st.success("✅ Tam zamanı! Alerjenlerle (yumurta, yer fıstığı) erken tanıştırma tolerans geliştirir.")
        if "Kaka kanlı/mukuslu" in belirti:
            st.warning("⚠️ Non-IgE aracılı besin alerjisi (Proktokolit) açısından değerlendirme gerekebilir.")

# --- MODÜL 2: ASTIM VE IOS İZLEMİ ---
elif modul == "Astım & IOS İzlemi":
    st.header("🫁 Çocukluk Çağı Astım ve Teknoloji")
    st.write("İmpuls Osilometri (IOS) verileriyle zenginleştirilmiş takip modeli.")
    
    gece_oksurugu = st.checkbox("Haftada 2'den fazla gece öksürüğü var mı?")
    vit_d = st.number_input("Vitamin D Düzeyi (ng/mL):", 0, 100, 25)
    
    if vit_d < 30:
        st.error("❗ Düşük Vitamin D düzeyi atak riskini artırır. Modelimiz takviye önermektedir.")
    
    st.subheader("📊 IOS Parametre Analizi")
    st.write("Hocamızın IOS ratios (R5/R20) çalışmasına dayalı analiz:")
    r5_r20 = st.slider("R5/R20 Oranı:", 1.0, 2.5, 1.2)
    if r5_r20 > 1.5:
        st.warning("📉 Küçük havayolu tıkanıklığı (Small Airway Dysfunction) bulgusu saptandı.")

# --- MODÜL 3: ATOPİK DERMATİT (EGZAMA) ---
elif modul == "Atopik Dermatit (Egama)":
    st.header("🧴 Atopik Dermatit Bakım Modeli")
    kasinti = st.select_slider("Kaşıntı Şiddeti (VAS Skoru):", options=list(range(11)))
    alan = st.multiselect("Etkilenen Bölgeler:", ["Yüz", "Eklem içleri", "Gövde", "Saçlı deri"])
    
    if kasinti > 5:
        st.warning("🚨 Alevlenme Dönemi: Nemlendirici sıklığını artırın ve hekiminizin önerdiği anti-inflamatuar tedaviye başlayın.")
    st.info("💡 Unutmayın: Atopik yürüyüşün ilk basamağı cilt bariyerini korumaktır.")

# --- MODÜL 4: ANAFİLAKSİ ACİL EYLEM ---
elif modul == "Anafilaksi Acil Eylem":
    st.header("🆘 Anafilaksi (Alerjik Şok) Acil Karar Destek")
    st.error("ACİL DURUM SORGULAMASI")
    
    ses_kisikligi = st.checkbox("Ses kısıklığı veya yutkunma güçlüğü?")
    tansiyon_dusuk = st.checkbox("Halsizlik, baş dönmesi veya bayılma?")
    
    if ses_kisikligi or tansiyon_dusuk:
        st.markdown("## 💉 **ADRENALİN OTOENJEKTÖRÜNÜ UYGULAYIN!**")
        st.markdown("### 🚑 112'yi ARAYIN.")
    else:
        st.write("Belirtiler hafifse hastayı gözlemleyin ve antihistaminik dozunu kontrol edin.")

st.sidebar.markdown("---")
st.sidebar.write("© 2026 Sosyalfest Sağlık Modeli")
