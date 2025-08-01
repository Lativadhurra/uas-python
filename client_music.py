import streamlit as st

# Class Lagu
class Lagu:
    def _init_(self, judul, artis):
        self.judul = judul
        self.artis = artis

    def tampilkan_info(self):
        return f"{self.judul} - {self.artis}"

# Inisialisasi playlist jika belum ada
if 'playlist' not in st.session_state:
    st.session_state.playlist = []

st.markdown("<h1 style='text-align: center;'>🎵 Aplikasi Playlist Musik 🎵</h1>", unsafe_allow_html=True)

st.subheader("Pilihan Menu:")
st.markdown("""
1. Tampilkan semua lagu  
2. Tambah lagu  
3. Cari lagu  
4. Hapus semua lagu  
5. Keluar
""")

menu = st.text_input("Masukkan angka menu (1-5):")

# Fungsi menampilkan seluruh lagu
def tampilkan_semua():
    st.subheader("🎧 Daftar Lagu")
    if st.session_state.playlist:
        for i, lagu in enumerate(st.session_state.playlist):
            st.markdown(f"{i+1}.** {lagu.tampilkan_info()}")
    else:
        st.info("Belum ada lagu di playlist.")

# Fungsi cari lagu
def cari_lagu(keyword):
    return [lagu for lagu in st.session_state.playlist if keyword.lower() in lagu.judul.lower() or keyword.lower() in lagu.artis.lower()]

# 1. Tampilkan Semua Lagu
if menu == "1":
    tampilkan_semua()

# 2. Tambah Lagu
elif menu == "2":
    st.subheader("➕ Tambah Lagu")
    judul = st.text_input("Masukkan Judul Lagu")
    artis = st.text_input("Masukkan Nama Artis")
    if st.button("Simpan Lagu"):
        if judul and artis:
            lagu = Lagu(judul, artis)
            st.session_state.playlist.append(lagu)
            st.success("Lagu berhasil ditambahkan.")
        else:
            st.warning("Judul dan artis wajib diisi.")

# 3. Cari Lagu
elif menu == "3":
    st.subheader("🔍 Cari Lagu")
    keyword = st.text_input("Masukkan kata kunci judul atau artis:")
    if keyword:
        hasil = cari_lagu(keyword)
        if hasil:
            st.write("### Hasil Pencarian:")
            for lagu in hasil:
                st.markdown(f"🔸 {lagu.tampilkan_info()}")
        else:
            st.warning("Lagu tidak ditemukan.")

# 4. Hapus Semua Lagu
elif menu == "4":
    st.subheader("⚠ Hapus Semua Lagu")
    if st.button("Hapus Semua Sekarang"):
        st.session_state.playlist.clear()
        st.success("Semua lagu berhasil dihapus.")

# 5. Keluar
elif menu == "5":
    st.info("Terima kasih telah menggunakan aplikasi playlist musik.")

# Validasi input menu
elif menu != "":
    st.warning("Masukkan angka menu 1 - 5.")