import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Audit Sistem Informasi COBIT", page_icon="📊", layout="wide")

INDIKATOR = {'EDM – Evaluate, Direct and Monitor': ['Manajemen menetapkan arah dan tujuan tata kelola TI.', 'Tanggung jawab dan wewenang pengelolaan TI ditetapkan dengan jelas.', 'Manajemen mengevaluasi manfaat investasi dan penggunaan TI.', 'Risiko terkait penggunaan TI dipantau oleh manajemen.', 'Kinerja tata kelola TI ditinjau secara berkala.'], 'APO – Align, Plan and Organize': ['Perusahaan memiliki rencana strategis TI yang selaras dengan tujuan bisnis.', 'Kebijakan dan prosedur penggunaan TI tersedia dan terdokumentasi.', 'Sumber daya manusia TI memiliki kompetensi sesuai tugasnya.', 'Anggaran dan sumber daya TI direncanakan dengan baik.', 'Risiko dan keamanan informasi dipertimbangkan dalam perencanaan TI.'], 'BAI – Build, Acquire and Implement': ['Kebutuhan pengguna dianalisis sebelum sistem/aplikasi dikembangkan atau dibeli.', 'Pengadaan perangkat keras dan perangkat lunak mengikuti prosedur yang ditetapkan.', 'Perubahan pada sistem diuji sebelum diterapkan ke lingkungan operasional.', 'Dokumentasi sistem dan konfigurasi diperbarui setelah perubahan.', 'Implementasi sistem baru disertai pelatihan dan evaluasi pengguna.'], 'DSS – Deliver, Service and Support': ['Layanan TI memiliki prosedur operasional dan standar layanan.', 'Gangguan atau insiden TI dicatat, ditangani, dan dipantau sampai selesai.', 'Data perusahaan dicadangkan secara berkala dan diuji pemulihannya.', 'Akses pengguna ke sistem diberikan sesuai kebutuhan dan kewenangan.', 'Perangkat dan jaringan dipelihara untuk menjaga ketersediaan layanan.'], 'MEA – Monitor, Evaluate and Assess': ['Kinerja layanan dan sistem TI dipantau menggunakan indikator yang jelas.', 'Kepatuhan terhadap kebijakan dan prosedur TI dievaluasi berkala.', 'Temuan audit atau evaluasi TI didokumentasikan.', 'Tindak lanjut atas temuan dan kelemahan TI dipantau.', 'Manajemen menerima laporan berkala mengenai kondisi dan kinerja TI.']}

REKOMENDASI = {
    "EDM": "Perkuat arahan, pembagian tanggung jawab, pemantauan risiko, dan evaluasi manfaat TI oleh manajemen.",
    "APO": "Lengkapi strategi, kebijakan, perencanaan anggaran, kompetensi SDM, serta pengelolaan risiko TI.",
    "BAI": "Tingkatkan analisis kebutuhan, pengujian perubahan, dokumentasi, dan pelatihan saat implementasi sistem.",
    "DSS": "Perbaiki pencatatan insiden, backup dan uji pemulihan, pengendalian akses, serta pemeliharaan layanan.",
    "MEA": "Tetapkan indikator kinerja, lakukan evaluasi kepatuhan berkala, dan pantau penyelesaian temuan."
}

def kategori(nilai):
    if nilai < 1: return "0 – Belum ada"
    if nilai < 2: return "1 – Sangat awal"
    if nilai < 3: return "2 – Mulai diterapkan"
    if nilai < 4: return "3 – Telah ditetapkan"
    if nilai < 5: return "4 – Terkelola dan terukur"
    return "5 – Optimal"

st.title("📊 Aplikasi Audit Sistem Informasi Berbasis COBIT")
st.caption("Prototipe tugas AUSI – lima domain COBIT, lima indikator per domain")

with st.sidebar:
    st.header("Identitas Audit")
    perusahaan = st.text_input("Nama perusahaan", "PT Maju Jaya")
    unit = st.text_input("Unit yang diaudit", "Divisi Teknologi Informasi")
    auditor = st.text_input("Nama auditor", "")
    st.markdown("---")
    st.markdown("**Skala penilaian 0–5**")
    st.write("0 = Belum ada")
    st.write("1 = Sangat awal")
    st.write("2 = Mulai diterapkan")
    st.write("3 = Telah ditetapkan")
    st.write("4 = Terkelola dan terukur")
    st.write("5 = Optimal")

st.subheader("Petunjuk")
st.write("Berikan skor berdasarkan hasil observasi, wawancara, atau bukti audit. Skor awal setiap indikator adalah 0; ubah sesuai kondisi perusahaan. Data yang tampil bukan hasil audit nyata.")

scores = {}
with st.form("form_audit"):
    for domain, pertanyaan_list in INDIKATOR.items():
        st.markdown(f"### {domain}")
        domain_scores = []
        for i, pertanyaan in enumerate(pertanyaan_list):
            score = st.select_slider(
                f"{i+1}. {pertanyaan}",
                options=[0, 1, 2, 3, 4, 5],
                value=0,
                key=f"{domain}_{i}"
            )
            domain_scores.append(score)
        scores[domain] = domain_scores
    submitted = st.form_submit_button("Hitung hasil audit", type="primary", use_container_width=True)

if submitted:
    rows = []
    for domain, pertanyaan_list in INDIKATOR.items():
        for i, pertanyaan in enumerate(pertanyaan_list):
            rows.append({
                "Perusahaan": perusahaan,
                "Unit": unit,
                "Auditor": auditor,
                "Domain": domain,
                "No": i + 1,
                "Indikator Audit": pertanyaan,
                "Skor": scores[domain][i]
            })
    df = pd.DataFrame(rows)
    summary = df.groupby("Domain", as_index=False)["Skor"].mean()
    summary.rename(columns={"Skor": "Rata-rata Skor"}, inplace=True)
    summary["Rata-rata Skor"] = summary["Rata-rata Skor"].round(2)
    summary["Tingkat"] = summary["Rata-rata Skor"].apply(kategori)
    overall = df["Skor"].mean()

    st.markdown("---")
    st.subheader("Hasil Penilaian")
    c1, c2, c3 = st.columns(3)
    c1.metric("Rata-rata keseluruhan", f"{overall:.2f} / 5")
    c2.metric("Jumlah domain", "5")
    c3.metric("Jumlah indikator", str(len(df)))
    st.write("**Tingkat keseluruhan:**", kategori(overall))
    st.dataframe(summary, use_container_width=True, hide_index=True)

    st.subheader("Grafik rata-rata per domain")
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.bar(summary["Domain"], summary["Rata-rata Skor"])
    ax.set_ylim(0, 5)
    ax.set_ylabel("Rata-rata skor (0–5)")
    ax.set_xlabel("Domain COBIT")
    ax.tick_params(axis="x", rotation=20)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    fig.tight_layout()
    st.pyplot(fig)

    st.subheader("Rekomendasi awal")
    for _, row in summary.iterrows():
        kode = row["Domain"].split(" ")[0]
        if row["Rata-rata Skor"] >= 4:
            saran = "Pertahankan pengendalian yang sudah berjalan dan lakukan peningkatan berkelanjutan."
        else:
            saran = REKOMENDASI[kode]
        st.write(f"**{kode}** — {saran}")

    st.subheader("Rincian skor indikator")
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.download_button(
        "Unduh hasil audit (CSV)",
        data=df.to_csv(index=False).encode("utf-8-sig"),
        file_name="hasil_audit_cobit.csv",
        mime="text/csv"
    )
else:
    st.info("Isi skor pada kelima domain, kemudian klik **Hitung hasil audit**.")
