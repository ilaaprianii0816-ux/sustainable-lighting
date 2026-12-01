# ==========================================================
# PROGRAM SUSTAINABLE LIGHTING RECOMMENDATION SYSTEM
# Sistem Rekomendasi Penggunaan Lampu Berkelanjutan
# ==========================================================

import streamlit as st
import pandas as pd

# ==========================================================
# KAMUS
# ==========================================================
# gedung : str
# kondisi_cuaca : str
# kondisi_lampu : str
# kondisi_tirai : str
# intensitas_cahaya : int
# lux_lampu_mati : int
# lux_lampu_nyala : int
# tirai_lampu_mati : str
# tirai_lampu_nyala : str
# data_pencahayaan : dict
# data_rekomendasi : dict
# data_terpilih : dict
# rekomendasi : str
# alasan_rekomendasi : str
# data_perbandingan : DataFrame


# ==========================================================
# 1. PENGATURAN APLIKASI
# ==========================================================

st.set_page_config(
    page_title="Sustainable Lighting Recommendation System",
    page_icon="💡",
    layout="wide"
)


# ==========================================================
# 2. FUNGSI BANTU TAMPILAN
# ==========================================================

def tampilkan_html(html):
    """
    Menampilkan HTML lewat st.markdown.

    Markdown menganggap baris kosong sebagai akhir blok HTML dan baris
    dengan indentasi 4 spasi sebagai blok kode, sehingga HTML yang ditulis
    bertingkat dan berspasi bisa tampil sebagai teks mentah. Fungsi ini
    membuang indentasi dan baris kosong agar HTML selalu dirender benar.
    """
    html_rapi = " ".join(
        baris.strip() for baris in html.splitlines() if baris.strip()
    )
    st.markdown(html_rapi, unsafe_allow_html=True)


# ==========================================================
# 3. PENGATURAN WARNA DAN TAMPILAN
# ==========================================================

tampilkan_html(
    """
    <style>

    /* Background website */
    .stApp {
        background-color: #F5F8FC;
    }

    /* Mengatur lebar halaman */
    .block-container {
        max-width: 1150px;
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    /* Header */
    .header-box {
        background: linear-gradient(120deg, #DCEEFF, #FFF4C7);
        padding: 35px 30px;
        border-radius: 25px;
        margin-bottom: 25px;
    }

    .header-subtitle {
        color: #65758B;
        font-size: 15px;
        margin-bottom: 5px;
    }

    .header-title {
        color: #315C85;
        font-size: 35px;
        font-weight: 800;
        line-height: 1.2;
    }

    .header-description {
        color: #526F8D;
        font-size: 16px;
        margin-top: 12px;
    }

    /* Kotak rekomendasi */
    .recommendation-box {
        background: linear-gradient(135deg, #FFF4C7, #FFE99D);
        border: 2px solid #F0D36C;
        padding: 28px;
        border-radius: 22px;
        margin-top: 15px;
        margin-bottom: 20px;
    }

    .recommendation-title {
        color: #80631B;
        font-size: 14px;
        font-weight: 700;
        letter-spacing: 1px;
    }

    .recommendation-main {
        color: #594715;
        font-size: 35px;
        font-weight: 900;
        margin-top: 8px;
        margin-bottom: 8px;
    }

    .recommendation-description {
        color: #705D24;
        font-size: 16px;
    }

    /* Subjudul */
    .section-title {
        color: #315C85;
        font-size: 22px;
        font-weight: 800;
        margin-top: 15px;
    }

    /* Footer */
    .footer-box {
        text-align: center;
        padding: 20px;
        color: #65758B;
        font-size: 13px;
    }

    /* Tampilan HP */
    @media (max-width: 768px) {

        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
            padding-top: 1rem;
        }

        .header-box {
            padding: 25px 20px;
        }

        .header-title {
            font-size: 27px;
        }

        .recommendation-main {
            font-size: 28px;
        }

        .recommendation-box {
            padding: 20px;
        }

    }

    </style>
    """
)


# ==========================================================
# 4. DATA PENGUKURAN PENCAHAYAAN
# ==========================================================

data_pencahayaan = {

    "GKU 1": {
        "Cerah / Panas": {
            "Lampu Mati": {"lux": 235, "tirai": "Tirai dibuka"},
            "Lampu Nyala": {"lux": 469, "tirai": "Tirai dibuka"}
        },
        "Mendung / Hujan": {
            "Lampu Mati": {"lux": 118, "tirai": "Tirai dibuka"},
            "Lampu Nyala": {"lux": 352, "tirai": "Tirai dibuka"}
        }
    },

    "Gedung D": {
        "Cerah / Panas": {
            "Lampu Mati": {"lux": 63, "tirai": "Tirai dibuka"},
            "Lampu Nyala": {"lux": 257, "tirai": "Tirai ditutup"}
        },
        "Mendung / Hujan": {
            "Lampu Mati": {"lux": 32, "tirai": "Tirai dibuka"},
            "Lampu Nyala": {"lux": 257, "tirai": "Tirai ditutup"}
        }
    },

    "Labtek 1A": {
        "Cerah / Panas": {
            "Lampu Mati": {"lux": 414, "tirai": "Tidak dicatat"},
            "Lampu Nyala": {"lux": 425, "tirai": "Tidak dicatat"}
        },
        "Mendung / Hujan": {
            "Lampu Mati": {"lux": 207, "tirai": "Tidak dicatat"},
            "Lampu Nyala": {"lux": 218, "tirai": "Tidak dicatat"}
        }
    }

}


# ==========================================================
# 5. DATA REKOMENDASI PENGGUNAAN LAMPU
# ==========================================================

data_rekomendasi = {

    "GKU 1": {
        "Cerah / Panas": {
            "rekomendasi": "MATIKAN LAMPU",
            "alasan": (
                "Manfaatkan cahaya alami dari luar ruangan "
                "dengan membuka tirai."
            ),
            "lampu": "Lampu Mati"
        },
        "Mendung / Hujan": {
            "rekomendasi": "NYALAKAN LAMPU",
            "alasan": (
                "Cahaya alami berkurang sehingga penggunaan "
                "lampu dapat membantu pencahayaan ruangan."
            ),
            "lampu": "Lampu Nyala"
        }
    },

    "Gedung D": {
        "Cerah / Panas": {
            "rekomendasi": "NYALAKAN LAMPU",
            "alasan": (
                "Data pencahayaan alami menunjukkan cahaya "
                "yang masuk masih relatif rendah. "
                "Manfaatkan lampu untuk membantu pencahayaan."
            ),
            "lampu": "Lampu Nyala"
        },
        "Mendung / Hujan": {
            "rekomendasi": "NYALAKAN LAMPU",
            "alasan": (
                "Saat cuaca mendung atau hujan, cahaya alami "
                "yang masuk semakin berkurang."
            ),
            "lampu": "Lampu Nyala"
        }
    },

    "Labtek 1A": {
        "Cerah / Panas": {
            "rekomendasi": "MATIKAN LAMPU",
            "alasan": (
                "Cahaya alami sudah dapat dimanfaatkan. "
                "Perbedaan hasil pengukuran antara lampu "
                "mati dan lampu nyala relatif kecil."
            ),
            "lampu": "Lampu Mati"
        },
        "Mendung / Hujan": {
            "rekomendasi": "MATIKAN LAMPU",
            "alasan": (
                "Berdasarkan data yang tersedia, perbedaan "
                "intensitas cahaya antara lampu mati dan "
                "lampu nyala relatif kecil."
            ),
            "lampu": "Lampu Mati"
        }
    }

}


# ==========================================================
# 6. HEADER WEBSITE
# ==========================================================

tampilkan_html(
    """
    <div class="header-box">

        <div class="header-subtitle">
            SUSTAINABLE CAMPUS INITIATIVE
        </div>

        <div class="header-title">
            Sustainable Lighting<br>
            Recommendation System
        </div>

        <div class="header-description">
            A smarter way to use lighting.
            Optimize natural light, reduce unnecessary
            electricity usage, and create a more sustainable campus.
        </div>

    </div>
    """
)


# ==========================================================
# 7. PEMILIHAN GEDUNG DAN KONDISI CUACA
# ==========================================================

tampilkan_html('<div class="section-title">Explore Your Room</div>')

st.write(
    "Pilih gedung dan kondisi cuaca untuk melihat "
    "rekomendasi penggunaan lampu."
)

kolom_gedung, kolom_cuaca = st.columns(2)

with kolom_gedung:
    gedung = st.selectbox(
        "Pilih Gedung",
        list(data_pencahayaan.keys())
    )

with kolom_cuaca:
    kondisi_cuaca = st.selectbox(
        "Kondisi Cuaca",
        ["Cerah / Panas", "Mendung / Hujan"]
    )


# ==========================================================
# 8. FUNGSI ANALISIS PENCAHAYAAN
# ==========================================================

def analisis_pencahayaan(gedung, kondisi_cuaca):
    """Mengambil rekomendasi dan data pengukuran sesuai pilihan."""

    # Data rekomendasi sesuai pilihan
    data_terpilih = data_rekomendasi[gedung][kondisi_cuaca]

    # Kondisi lampu yang direkomendasikan
    kondisi_lampu = data_terpilih["lampu"]

    # Data pengukuran pada kondisi lampu tersebut
    data_ukur = data_pencahayaan[gedung][kondisi_cuaca][kondisi_lampu]
    intensitas_cahaya = data_ukur["lux"]
    kondisi_tirai = data_ukur["tirai"]

    rekomendasi = data_terpilih["rekomendasi"]
    alasan_rekomendasi = data_terpilih["alasan"]

    return (
        rekomendasi,
        alasan_rekomendasi,
        kondisi_lampu,
        intensitas_cahaya,
        kondisi_tirai
    )


# ==========================================================
# 9. MENJALANKAN ANALISIS
# ==========================================================

(
    rekomendasi,
    alasan_rekomendasi,
    kondisi_lampu,
    intensitas_cahaya,
    kondisi_tirai
) = analisis_pencahayaan(gedung, kondisi_cuaca)


# ==========================================================
# 10. SPOTLIGHT REKOMENDASI LAMPU
# ==========================================================

tampilkan_html('<div class="section-title">Lighting Recommendation</div>')

tampilkan_html(
    f"""
    <div class="recommendation-box">

        <div class="recommendation-title">
            RECOMMENDED LIGHTING ACTION
        </div>

        <div class="recommendation-main">
            {rekomendasi}
        </div>

        <div class="recommendation-description">
            {alasan_rekomendasi}
        </div>

    </div>
    """
)


# ==========================================================
# 11. INFORMASI INTENSITAS CAHAYA
# ==========================================================

tampilkan_html('<div class="section-title">Lighting Information</div>')

kolom_lux, kolom_lampu, kolom_tirai = st.columns(3)

with kolom_lux:
    st.metric(label="Light Intensity", value=f"{intensitas_cahaya} lux")

with kolom_lampu:
    st.metric(label="Lamp Condition", value=kondisi_lampu)

with kolom_tirai:
    st.metric(label="Curtain Condition", value=kondisi_tirai)


# ==========================================================
# 12. PERBANDINGAN INTENSITAS CAHAYA
# ==========================================================

tampilkan_html('<div class="section-title">Lighting Comparison</div>')

st.write(
    "Perbandingan intensitas cahaya pada kondisi lampu mati "
    "dan lampu nyala berdasarkan data pengukuran."
)

# Data lampu mati dan lampu nyala untuk pilihan saat ini
data_cuaca = data_pencahayaan[gedung][kondisi_cuaca]

lux_lampu_mati = data_cuaca["Lampu Mati"]["lux"]
lux_lampu_nyala = data_cuaca["Lampu Nyala"]["lux"]
tirai_lampu_mati = data_cuaca["Lampu Mati"]["tirai"]
tirai_lampu_nyala = data_cuaca["Lampu Nyala"]["tirai"]

data_perbandingan = pd.DataFrame(
    {
        "Kondisi Lampu": ["Lampu Mati", "Lampu Nyala"],
        "Intensitas Cahaya (lux)": [lux_lampu_mati, lux_lampu_nyala]
    }
)

st.bar_chart(
    data_perbandingan,
    x="Kondisi Lampu",
    y="Intensitas Cahaya (lux)",
    color="#6FA8DC"
)


# ==========================================================
# 13. DETAIL DATA PENGUKURAN
# ==========================================================

with st.expander("Lihat Detail Data Pengukuran"):

    st.write(f"**Gedung:** {gedung}")
    st.write(f"**Kondisi cuaca:** {kondisi_cuaca}")

    st.write("**Data kondisi lampu mati:**")
    st.write(f"- Intensitas cahaya: {lux_lampu_mati} lux")
    st.write(f"- Kondisi tirai: {tirai_lampu_mati}")

    st.write("**Data kondisi lampu nyala:**")
    st.write(f"- Intensitas cahaya: {lux_lampu_nyala} lux")
    st.write(f"- Kondisi tirai: {tirai_lampu_nyala}")


# ==========================================================
# 14. FOOTER
# ==========================================================

st.divider()

tampilkan_html(
    """
    <div class="footer-box">

        <b>Sustainable Lighting Recommendation System</b><br>

        Sustainable Campus Initiative<br><br>

        Use natural light wisely, save energy sustainably. 🌱

    </div>
    """
)