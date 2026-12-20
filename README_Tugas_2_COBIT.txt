# Petunjuk menjalankan Tugas 2 AUSI – Implementasi COBIT

## Isi folder
- `Tugas_2_Implementasi_COBIT_Jupyter.ipynb` — notebook untuk dijalankan di Jupyter.
- `app_streamlit_cobit.py` — aplikasi web Streamlit.
- `requirements_cobit.txt` — daftar library.

## A. Menjalankan Jupyter Notebook
1. Install Python (jika belum ada).
2. Buka Command Prompt/Terminal pada folder file.
3. Jalankan: `pip install -r requirements_cobit.txt`
4. Jalankan: `jupyter notebook`
5. Buka `Tugas_2_Implementasi_COBIT_Jupyter.ipynb`.
6. Pilih **Kernel > Restart & Run All**.
7. Ganti nama perusahaan, unit, dan skor simulasi sesuai objek audit.

## B. Menjalankan Streamlit
1. Buka Command Prompt/Terminal pada folder file.
2. Install library: `pip install -r requirements_cobit.txt`
3. Jalankan: `streamlit run app_streamlit_cobit.py`
4. Browser akan membuka aplikasi audit.
5. Isi identitas perusahaan, beri skor 0–5 untuk setiap indikator, lalu klik **Hitung hasil audit**.
6. Unduh hasil audit melalui tombol CSV.

## Metode penilaian
Program menghitung rata-rata skor setiap domain dan rata-rata keseluruhan. Skala 0–5 merupakan skala penilaian sederhana untuk prototipe tugas. Indikator merupakan checklist operasional yang disusun untuk simulasi, bukan daftar resmi proses COBIT secara verbatim. Penilaian nyata harus didukung bukti audit.

## Lima domain
EDM (Evaluate, Direct and Monitor), APO (Align, Plan and Organize), BAI (Build, Acquire and Implement), DSS (Deliver, Service and Support), dan MEA (Monitor, Evaluate and Assess).
