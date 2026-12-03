
# ==========================================================
# SUSTAINABLE LIGHTING RECOMMENDATION SYSTEM
# Sistem Rekomendasi Penggunaan Lampu Berkelanjutan
# ==========================================================

import altair as alt
import pandas as pd
import streamlit as st


# ==========================================================
# KAMUS
# ==========================================================
# STANDAR_LUX : float -> batas minimum pencahayaan
# FAKTOR_MENDUNG : float -> perkiraan pengurangan cahaya alami
# DATA_CERAH : dict -> data pengukuran setiap gedung
# gedung, cuaca : str -> pilihan pengguna
# kondisi_lampu : str -> kondisi lampu saat ini
# lux_mati : float -> intensitas cahaya ketika lampu mati
# lux_nyala : float -> intensitas cahaya ketika lampu nyala
# lux_saat_ini : float -> intensitas sesuai pilihan pengguna
# estimasi : bool -> penanda perhitungan kondisi mendung


# ==========================================================
# 1. KONFIGURASI
# ==========================================================

st.set_page_config(
    page_title="Sustainable Lighting Recommendation System",
    page_icon="💡",
    layout="wide"
)

STANDAR_LUX = 300

# Perkiraan sisa cahaya alami ketika mendung atau hujan
FAKTOR_MENDUNG = 0.5

# Data pengukuran awal setiap gedung
DATA_CERAH = {
    "GKU 1": {
        "nyala": 480.5,
        "mati": 310.0,
        "catatan": ""
    },

    "Gedung D": {
        "nyala": 336.0,
        "mati": 113.5,
        "catatan": ""
    },

    "Labtek 1A": {
        "nyala": 425.0,
        "mati": 414.0,
        "catatan": ""
    }
}

CUACA = [
    "Cerah / Panas",
    "Mendung / Hujan"
]

KONDISI_LAMPU = [
    "Lampu Mati",
    "Lampu Nyala"
]


# ==========================================================
# 2. TAMPILAN (CSS)
# ==========================================================

def tampilkan_html(html):
    """Menampilkan HTML pada halaman Streamlit."""
    rapi = " ".join(
        b.strip() for b in html.splitlines() if b.strip()
    )
    st.markdown(rapi, unsafe_allow_html=True)


tampilkan_html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');

html, body, .stApp {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #F4F7FB;
}

.block-container {
    max-width: 1100px;
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

.hero {
    background: linear-gradient(135deg, #0F2A47 0%, #1E4F8A 100%);
    border-radius: 20px;
    padding: 36px 34px;
    margin-bottom: 18px;
}

.hero-tag {
    color: #F5C451;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
}

.hero-title {
    color: #FFFFFF;
    font-size: 36px;
    font-weight: 800;
    line-height: 1.2;
    margin: 8px 0;
}

.hero-desc {
    color: #C9D8EA;
    font-size: 15px;
    max-width: 640px;
}

.fact {
    background: #FFF8E1;
    border-left: 5px solid #F5C451;
    border-radius: 12px;
    padding: 16px 20px;
    margin-bottom: 22px;
    color: #5C4A12;
    font-size: 15px;
}

.section-title {
    color: #0F2A47;
    font-size: 20px;
    font-weight: 800;
    margin: 18px 0 8px;
}

.rec {
    border-radius: 18px;
    padding: 26px 28px;
    margin: 10px 0 18px;
}

.rec-on {
    background: #FFF4D6;
    border: 2px solid #F5C451;
}

.rec-off {
    background: #E3F5EA;
    border: 2px solid #5FB57E;
}

.rec-label {
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
    color: #4B5B70;
}

.rec-main {
    font-size: 34px;
    font-weight: 800;
    color: #0F2A47;
    margin: 6px 0;
}

.rec-desc {
    font-size: 15px;
    color: #33445A;
}

[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E1E8F2;
    border-radius: 14px;
    padding: 14px 18px;
}

.footer {
    text-align: center;
    color: #65758B;
    font-size: 13px;
    padding: 18px 0 4px;
}

@media (max-width: 768px) {
    .hero {
        padding: 24px 20px;
    }

    .hero-title {
        font-size: 26px;
    }

    .rec-main {
        font-size: 26px;
    }
}
</style>
""")


# ==========================================================
# 3. LOGIKA DATA DAN REKOMENDASI
# ==========================================================

def ambil_data(gedung, cuaca):
    """Mengambil nilai lux lampu mati dan lampu nyala."""

    data = DATA_CERAH[gedung]

    lux_mati = data["mati"]
    lux_nyala = data["nyala"]

    estimasi = cuaca != CUACA[0]

    if estimasi:
        # Cahaya alami berkurang ketika mendung atau hujan
        lux_mati = lux_mati * FAKTOR_MENDUNG

        # Kontribusi cahaya lampu dipertahankan
        lux_nyala = max(
            lux_mati,
            lux_nyala - (data["mati"] - lux_mati)
        )

    lux_mati = round(lux_mati, 1)
    lux_nyala = round(lux_nyala, 1)

    return lux_mati, lux_nyala, estimasi


def analisis(lux_mati, kondisi_lampu):
    """Menentukan rekomendasi berdasarkan cahaya tanpa lampu."""

    if lux_mati >= STANDAR_LUX:

        if kondisi_lampu == "Lampu Nyala":
            return (
                "MATIKAN LAMPU",
                "rec-off",
                "Cahaya alami sudah mencukupi meskipun lampu dimatikan. "
                "Lampu dapat dimatikan untuk menghemat energi."
            )

        return (
            "PERTAHANKAN LAMPU MATI",
            "rec-off",
            "Cahaya alami sudah mencukupi. Lampu tidak perlu dinyalakan "
            "sehingga penggunaan energi dapat dikurangi."
        )

    else:

        if kondisi_lampu == "Lampu Mati":
            return (
                "NYALAKAN LAMPU",
                "rec-on",
                "Cahaya alami belum mencukupi kebutuhan pencahayaan. "
                "Lampu disarankan untuk dinyalakan."
            )

        return (
            "PERTAHANKAN LAMPU NYALA",
            "rec-on",
            "Cahaya alami belum mencukupi kebutuhan pencahayaan. "
            "Lampu sebaiknya tetap dinyalakan."
        )


# ==========================================================
# 4. HEADER
# ==========================================================

tampilkan_html("""
<div class="hero">
    <div class="hero-tag">SUSTAINABLE CAMPUS INITIATIVE</div>

    <div class="hero-title">
        Sustainable Lighting<br>
        Recommendation System
    </div>

    <div class="hero-desc">
        Optimalkan cahaya alami, kurangi pemakaian listrik yang tidak perlu,
        dan wujudkan kampus yang lebih berkelanjutan.
    </div>
</div>
""")

tampilkan_html(f"""
<div class="fact">
    💡 <b>Tahukah kamu?</b>
    Untuk kegiatan belajar mengajar, intensitas cahaya minimum
    yang digunakan sebagai acuan sistem ini adalah
    <b>{STANDAR_LUX} lux</b>.
    Yuk cek intensitas cahaya di gedung kelasmu!
</div>
""")


# ==========================================================
# 5. PILIHAN PENGGUNA
# ==========================================================

kol1, kol2, kol3 = st.columns(3)

with kol1:
    gedung = st.selectbox(
        "Pilih Gedung",
        list(DATA_CERAH.keys())
    )

with kol2:
    cuaca = st.selectbox(
        "Kondisi Cuaca",
        CUACA
    )

with kol3:
    kondisi_lampu = st.selectbox(
        "Kondisi Lampu Saat Ini",
        KONDISI_LAMPU
    )


# Mengambil data berdasarkan pilihan pengguna
lux_mati, lux_nyala, estimasi = ambil_data(
    gedung,
    cuaca
)

# Menentukan nilai lux sesuai kondisi lampu yang dipilih
if kondisi_lampu == "Lampu Mati":
    lux_saat_ini = lux_mati
else:
    lux_saat_ini = lux_nyala

# Menentukan rekomendasi
rekomendasi, kelas, alasan = analisis(
    lux_mati,
    kondisi_lampu
)


# ==========================================================
# 6. TAB HALAMAN
# ==========================================================

tab_rek, tab_banding, tab_info = st.tabs([
    "Rekomendasi",
    "Perbandingan Gedung",
    "Tentang Data"
])


# ==========================================================
# 7. TAB REKOMENDASI
# ==========================================================

with tab_rek:

    tampilkan_html(f"""
    <div class="rec {kelas}">
        <div class="rec-label">REKOMENDASI TINDAKAN</div>
        <div class="rec-main">{rekomendasi}</div>
        <div class="rec-desc">{alasan}</div>
    </div>
    """)

    # Menampilkan hasil intensitas cahaya
    m1, m2, m3 = st.columns(3)

    m1.metric(
        "Lampu Mati",
        f"{lux_mati:.1f} lux"
    )

    m2.metric(
        "Lampu Nyala",
        f"{lux_nyala:.1f} lux"
    )

    m3.metric(
        "Kondisi Saat Ini",
        f"{lux_saat_ini:.1f} lux"
    )

    st.caption(
        f"Data yang ditampilkan merupakan hasil untuk {gedung} "
        f"pada kondisi cuaca {cuaca.lower()}."
    )

    tampilkan_html(
        '<div class="section-title">'
        'Perbandingan Intensitas Cahaya'
        '</div>'
    )

    # Membuat grafik perbandingan lampu mati dan nyala
    df = pd.DataFrame({
        "Kondisi Lampu": [
            "Lampu Mati",
            "Lampu Nyala"
        ],

        "Lux": [
            lux_mati,
            lux_nyala
        ]
    })

    batang = alt.Chart(df).mark_bar(
        cornerRadiusTopLeft=8,
        cornerRadiusTopRight=8,
        size=70
    ).encode(
        x=alt.X(
            "Kondisi Lampu:N",
            sort=None,
            title=None,
            axis=alt.Axis(labelAngle=0)
        ),

        y=alt.Y(
            "Lux:Q",
            title="Intensitas cahaya (lux)"
        ),

        color=alt.Color(
            "Kondisi Lampu:N",
            legend=None,
            scale=alt.Scale(
                domain=["Lampu Mati", "Lampu Nyala"],
                range=["#8FB4E3", "#F5C451"]
            )
        ),

        tooltip=[
            "Kondisi Lampu",
            "Lux"
        ]
    )

    # Garis batas 300 lux
    garis = alt.Chart(
        pd.DataFrame({"y": [STANDAR_LUX]})
    ).mark_rule(
        color="#DC2626",
        strokeDash=[6, 4],
        size=2
    ).encode(
        y="y:Q"
    )

    st.altair_chart(
        (batang + garis).properties(height=320),
        use_container_width=True
    )

    st.caption(
        f"Garis merah putus-putus menunjukkan batas "
        f"{STANDAR_LUX} lux."
    )


# ==========================================================
# 8. TAB PERBANDINGAN GEDUNG
# ==========================================================

with tab_banding:

    st.write(
        f"Perbandingan intensitas cahaya alami "
        f"pada kondisi **{cuaca}**."
    )

    baris = []

    for g in DATA_CERAH:

        alami, nyala, estimasi_g = ambil_data(
            g,
            cuaca
        )

        if alami >= STANDAR_LUX:
            status = "Memenuhi"
            tindakan = "Lampu dapat dimatikan"
        else:
            status = "Belum memenuhi"
            tindakan = "Lampu perlu dinyalakan"

        baris.append({
            "Gedung": g,
            "Lampu Mati (lux)": alami,
            "Lampu Nyala (lux)": nyala,
            "Status": status,
            "Rekomendasi": tindakan
        })

    df_gedung = pd.DataFrame(baris)

    # Grafik perbandingan seluruh gedung
    df_grafik = df_gedung.melt(
        id_vars=["Gedung"],
        value_vars=[
            "Lampu Mati (lux)",
            "Lampu Nyala (lux)"
        ],
        var_name="Kondisi Lampu",
        value_name="Intensitas (lux)"
    )

    batang_g = alt.Chart(df_grafik).mark_bar(
        cornerRadiusTopLeft=6,
        cornerRadiusTopRight=6
    ).encode(
        x=alt.X(
            "Gedung:N",
            title=None,
            sort=None
        ),

        y=alt.Y(
            "Intensitas (lux):Q",
            title="Intensitas cahaya (lux)"
        ),

        xOffset="Kondisi Lampu:N",

        color=alt.Color(
            "Kondisi Lampu:N",
            scale=alt.Scale(
                domain=[
                    "Lampu Mati (lux)",
                    "Lampu Nyala (lux)"
                ],
                range=["#8FB4E3", "#F5C451"]
            )
        ),

        tooltip=[
            "Gedung",
            "Kondisi Lampu",
            "Intensitas (lux)"
        ]
    )

    garis_g = alt.Chart(
        pd.DataFrame({"y": [STANDAR_LUX]})
    ).mark_rule(
        color="#DC2626",
        strokeDash=[6, 4],
        size=2
    ).encode(
        y="y:Q"
    )

    st.altair_chart(
        (batang_g + garis_g).properties(height=340),
        use_container_width=True
    )

    st.dataframe(
        df_gedung,
        hide_index=True,
        use_container_width=True
    )


# ==========================================================
# 9. TAB TENTANG DATA
# ==========================================================

with tab_info:

    st.markdown(f"""
**Cara kerja rekomendasi**

Sistem membandingkan intensitas cahaya ketika lampu mati
dan ketika lampu nyala.

- Jika cahaya saat lampu mati mencapai atau melebihi
  **{STANDAR_LUX} lux**, sistem menyarankan lampu dimatikan.
- Jika cahaya saat lampu mati kurang dari
  **{STANDAR_LUX} lux**, sistem menyarankan lampu dinyalakan.

**Kondisi data**

Data awal diperoleh dari pengukuran intensitas cahaya
pada masing-masing gedung.

Untuk kondisi mendung atau hujan, sistem menggunakan
perhitungan perkiraan berdasarkan faktor pengurangan
cahaya alami.
""")

    detail = pd.DataFrame([
        {
            "Gedung": g,
            "Lampu Nyala (lux)": v["nyala"],
            "Lampu Mati (lux)": v["mati"]
        }

        for g, v in DATA_CERAH.items()
    ])

    st.dataframe(
        detail,
        hide_index=True,
        use_container_width=True
    )

    st.caption(
        "Catatan: Pengukuran awal lampu nyala dan lampu mati "
        "dilakukan dengan kondisi tirai yang berbeda."
    )


# ==========================================================
# 10. FOOTER
# ==========================================================

st.divider()

tampilkan_html("""
<div class="footer">
    <b>Sustainable Lighting Recommendation System</b><br>
    Sustainable Campus Initiative<br>
    Gunakan cahaya alami dengan bijak,
    hemat energi secara berkelanjutan. 🌱
</div>
""")
