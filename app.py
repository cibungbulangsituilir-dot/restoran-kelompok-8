import streamlit as st
import json
import os
import time
import urllib.parse
from datetime import datetime
from PIL import Image

# ==========================================
# FUNGSI PENCARI & VALIDASI GAMBAR AMAN
# ==========================================
def cari_gambar_valid(nama_dasar):
    for ext in [".png", ".jpg", ".jpeg"]:
        nama_file = nama_dasar + ext
        if os.path.exists(nama_file) and os.path.getsize(nama_file) > 0:
            try:
                with Image.open(nama_file) as img:
                    img.verify()
                return nama_file
            except Exception:
                continue
    return None

FILE_LOGO = cari_gambar_valid("logo")
FILE_BANNER = cari_gambar_valid("banner")

# Konfigurasi Halaman
st.set_page_config(
    page_title="Restoran Kelompok 8 - Delivery",
    page_icon=FILE_LOGO if FILE_LOGO else "🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)

DATA_FILE = "data_restoran.json"
IMAGE_DIR = "images"
NO_WA_RESTORAN = "6285817760307"  # <-- GANTI dengan nomor WhatsApp Restoran (format 628xxx)

os.makedirs(IMAGE_DIR, exist_ok=True)

# ==========================================
# CUSTOM CSS (TEMA KULINER HANGAT & MODERN)
# ==========================================
st.markdown("""
<style>
    /* Paksa latar utama selalu krem terang & teks utama selalu gelap tajam */
    .stApp {
        background-color: #FFFBF7 !important;
        color: #212529 !important;
    }

    /* Pastikan semua label, paragraf, dan judul di halaman utama berwarna gelap */
    .stApp p, .stApp span, .stApp label, .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp div {
        color: #212529;
    }

    /* Sidebar tetap gradasi oranye-merah dengan teks putih yang jelas */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #FF512F 0%, #DD2476 100%) !important;
    }
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] .stCaption {
        color: #FFFFFF !important;
    }

    /* Paksa kotak input & dropdown agar background putih dan tulisan hitam */
    input, textarea, select, [data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        color: #212529 !important;
    }

    /* Banner Hero Header */
    .hero-banner {
        background: linear-gradient(135deg, #FF512F 0%, #F09819 100%);
        padding: 24px 30px;
        border-radius: 16px;
        box-shadow: 0 8px 20px rgba(255, 81, 47, 0.25);
        margin-bottom: 24px;
    }
    .hero-banner h1, .hero-banner p {
        color: #FFFFFF !important;
    }

    /* Badge Kategori */
    .badge-makanan {
        background-color: #FFE8D6;
        color: #D9480F !important;
        padding: 3px 10px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 700;
        display: inline-block;
        margin-bottom: 6px;
    }
    .badge-minuman {
        background-color: #D0EBFF;
        color: #1864AB !important;
        padding: 3px 10px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 700;
        display: inline-block;
        margin-bottom: 6px;
    }
    .badge-paket {
        background-color: #D3F9D8;
        color: #2B8A3E !important;
        padding: 3px 10px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 700;
        display: inline-block;
        margin-bottom: 6px;
    }

    /* Harga Menonjol */
    .harga-tag {
        color: #E8590C !important;
        font-size: 1.15rem;
        font-weight: 800;
        margin-top: 4px;
    }

    /* Kotak Ringkasan Total */
    .total-box {
        background: linear-gradient(135deg, #FFF4E6 0%, #FFE8CC 100%);
        border: 2px solid #FFA94D;
        border-radius: 12px;
        padding: 16px;
        margin: 12px 0;
        color: #212529 !important;
    }

    /* Tombol Utama */
    div.stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #FF512F 0%, #F09819 100%) !important;
        border: none;
        border-radius: 10px;
        font-weight: 700;
        padding: 0.6rem 1rem;
        box-shadow: 0 4px 12px rgba(255, 81, 47, 0.3);
    }
    div.stButton > button[kind="primary"] p,
    div.stButton > button[kind="primary"] span {
        color: #FFFFFF !important;
    }

    /* Tombol WhatsApp */
    .wa-btn {
        display: block;
        width: 100%;
        text-align: center;
        background: linear-gradient(90deg, #25D366 0%, #128C7E 100%);
        color: #FFFFFF !important;
        text-decoration: none !important;
        font-weight: 800;
        font-size: 1rem;
        padding: 12px 16px;
        border-radius: 10px;
        margin-top: 10px;
        box-shadow: 0 4px 14px rgba(37, 211, 102, 0.35);
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# FUNGSI HELPER DATA, GAMBAR & WHATSAPP
# ==========================================
def simpan_gambar(uploaded_file):
    if uploaded_file is not None:
        ext = os.path.splitext(uploaded_file.name)[1]
        nama_file_unik = f"menu_{int(time.time() * 1000)}{ext}"
        path_simpan = os.path.join(IMAGE_DIR, nama_file_unik)
        with open(path_simpan, "wb") as f:
            f.write(uploaded_file.getbuffer())
        return path_simpan
    return ""

def load_data():
    if not os.path.exists(DATA_FILE):
        default_data = {
            "menu": [
                {"id": 1, "nama": "Nasi Goreng Spesial Kelompok 8", "harga": 22000, "kategori": "Makanan", "tersedia": True, "gambar": ""},
                {"id": 2, "nama": "Ayam Bakar Madu + Lalapan", "harga": 25000, "kategori": "Makanan", "tersedia": True, "gambar": ""},
                {"id": 3, "nama": "Mie Tek-Tek Kuah Pedas", "harga": 18000, "kategori": "Makanan", "tersedia": True, "gambar": ""},
                {"id": 4, "nama": "Es Teh Manis Jumbo", "harga": 6000, "kategori": "Minuman", "tersedia": True, "gambar": ""},
                {"id": 5, "nama": "Es Jeruk Peras Segar", "harga": 8000, "kategori": "Minuman", "tersedia": True, "gambar": ""},
            ],
            "pesanan": [],
            "ongkir_wilayah": {
                "Area Kampus / Sekitar Restoran": 5000,
                "Dalam Kota (Jarak 3 - 7 km)": 10000,
                "Luar Kecamatan (Jarak > 7 km)": 15000
            }
        }
        save_data(default_data)
        return default_data
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def buat_link_wa(pesanan):
    pesan_teks = (
        f"Halo *Restoran Kelompok 8*! 👋\n"
        f"Saya ingin konfirmasi pesanan antar online:\n\n"
        f"🧾 *Kode Pesanan:* {pesanan['kode']}\n"
        f"👤 *Nama:* {pesanan['nama']}\n"
        f"📱 *No. HP:* {pesanan['no_hp']}\n"
        f"📍 *Zona:* {pesanan['wilayah']}\n"
        f"🏠 *Alamat:* {pesanan['alamat']}\n\n"
        f"🍽️ *Detail Pesanan:*\n{pesanan['items']}\n\n"
        f"💳 *Pembayaran:* {pesanan['metode_bayar']}\n"
        f"💰 *Total Bayar:* Rp {pesanan['total']:,}\n\n"
        f"Mohon segera diproses ya, terima kasih! 🙏"
    )
    teks_encoded = urllib.parse.quote(pesan_teks)
    return f"https://wa.me/{NO_WA_RESTORAN}?text={teks_encoded}"

def get_badge_html(kategori):
    if kategori == "Minuman":
        return f"<span class='badge-minuman'>🥤 {kategori}</span>"
    elif kategori == "Paket Hemat":
        return f"<span class='badge-paket'>🎁 {kategori}</span>"
    return f"<span class='badge-makanan'>🍛 {kategori}</span>"

def get_status_style(status):
    warna = {
        "Menunggu Konfirmasi": ("#FFF3BF", "#E67700", "⏳"),
        "Sedang Dimasak": ("#FFE8CC", "#D9480F", "🍳"),
        "Dalam Pengantaran Kurir": ("#D0EBFF", "#1864AB", "🛵"),
        "Selesai Diterima": ("#D3F9D8", "#2B8A3E", "✅")
    }
    bg, fg, icon = warna.get(status, ("#F1F3F5", "#495057", "📦"))
    return f"<span class='status-pill' style='background-color:{bg}; color:{fg};'>{icon} {status}</span>"

data = load_data()

# ==========================================
# SIDEBAR NAVIGASI (AMAN DARI ERROR GAMBAR)
# ==========================================
with st.sidebar:
    if FILE_LOGO:
        try:
            st.image(FILE_LOGO, use_container_width=True)
        except Exception:
            pass
    st.markdown("## 🍽️ Restoran Kelompok 8")
    st.markdown("Prodi Sistem Informasi — ITB Visi Nusantara")
    st.divider()
    halaman = st.radio(
        "Menu Navigasi:",
        ["🛵 Pesan Antar", "🔍 Lacak Pesanan", "🔐 Admin Restoran"]
    )
    st.divider()
    st.caption("🕒 Jam Operasional: 09.00 - 21.00 WIB")
    st.caption("📍 Layanan Delivery Resmi Kelompok 8")

# ==========================================
# HALAMAN 1: PELANGGAN (PESAN ANTAR + BANNER)
# ==========================================
if halaman == "🛵 Pesan Antar":
    banner_tampil = False
    if FILE_BANNER:
        try:
            st.image(FILE_BANNER, use_container_width=True)
            banner_tampil = True
        except Exception:
            banner_tampil = False

    if not banner_tampil:
        st.markdown("""
        <div class="hero-banner">
            <h1>🍽️ Restoran Kelompok 8 — Pesan Antar Online</h1>
            <p>Prodi Sistem Informasi • ITB Visi Nusantara | Pilih menu, isi alamat, kurir siap meluncur!</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    filter_kat = st.segmented_control(
        "Filter Kategori Menu:",
        ["Semua", "Makanan", "Minuman", "Paket Hemat"],
        default="Semua"
    )

    col_menu, col_form = st.columns([1.55, 1], gap="large")

    keranjang = []
    subtotal_makanan = 0

    with col_menu:
        st.subheader("📋 Daftar Menu Pilihan")
        for item in data["menu"]:
            if not item["tersedia"]:
                continue
            if filter_kat and filter_kat != "Semua" and item["kategori"] != filter_kat:
                continue

            with st.container(border=True):
                c_img, c_info, c_qty = st.columns([1.1, 2, 1], vertical_alignment="center")

                with c_img:
                    path_gambar = item.get("gambar", "")
                    gambar_ok = False
                    if path_gambar and os.path.exists(path_gambar) and os.path.getsize(path_gambar) > 0:
                        try:
                            st.image(path_gambar, use_container_width=True)
                            gambar_ok = True
                        except Exception:
                            gambar_ok = False

                    if not gambar_ok:
                        ikon = "🥤" if item["kategori"] == "Minuman" else "🍛"
                        st.markdown(
                            f"<div style='background: linear-gradient(135deg, #FFE8CC 0%, #FFD8A8 100%); "
                            f"height:100px; border-radius:12px; display:flex; flex-direction:column; "
                            f"align-items:center; justify-content:center; color:#D9480F;'>"
                            f"<span style='font-size:30px;'>{ikon}</span>"
                            f"<span style='font-size:11px; font-weight:600;'>Foto Belum Ada</span></div>",
                            unsafe_allow_html=True
                        )

                with c_info:
                    st.markdown(get_badge_html(item["kategori"]), unsafe_allow_html=True)
                    st.markdown(f"<div style='font-size:1.1rem; font-weight:700; color:#212529;'>{item['nama']}</div>", unsafe_allow_html=True)
                    st.markdown(f"<div class='harga-tag'>Rp {item['harga']:,}</div>", unsafe_allow_html=True)

                with c_qty:
                    qty = st.number_input("Porsi", min_value=0, max_value=50, value=0, key=f"qty_{item['id']}")
                    if qty > 0:
                        total_item = item["harga"] * qty
                        subtotal_makanan += total_item
                        keranjang.append(f"{item['nama']} (x{qty})")

    with col_form:
        st.subheader("🛵 Formulir Pengantaran")
        with st.container(border=True):
            nama = st.text_input("👤 Nama Penerima *", placeholder="Contoh: Budi Santoso")
            no_hp = st.text_input("📱 Nomor WhatsApp *", placeholder="Contoh: 08123456789")
            wilayah = st.selectbox("🗺️ Zona Pengantaran *", list(data["ongkir_wilayah"].keys()))
            alamat = st.text_area("🏠 Alamat Lengkap & Patokan *", placeholder="Jl. Merdeka No. 10, dekat masjid...")
            metode_bayar = st.selectbox("💳 Metode Pembayaran", ["COD (Bayar di Tempat ke Kurir)", "Transfer Bank / QRIS"])

            ongkir = data["ongkir_wilayah"][wilayah]
            total_akhir = subtotal_makanan + ongkir

            st.markdown(f"""
            <div class="total-box">
                <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
                    <span>Subtotal Menu ({len(keranjang)} item):</span>
                    <strong>Rp {subtotal_makanan:,}</strong>
                </div>
                <div style="display:flex; justify-content:space-between; margin-bottom:8px;">
                    <span>Ongkos Kirim:</span>
                    <strong>Rp {ongkir:,}</strong>
                </div>
                <hr style="margin:8px 0; border-color:#FFC078;">
                <div style="display:flex; justify-content:space-between; font-size:1.2rem; color:#D9480F;">
                    <strong>Total Bayar:</strong>
                    <strong>Rp {total_akhir:,}</strong>
                </div>
            </div>
            """, unsafe_allow_html=True)

            if st.button("✅ Simpan & Buat Pesanan", type="primary", use_container_width=True):
                if not keranjang:
                    st.error("Silakan pilih minimal 1 menu terlebih dahulu!")
                elif not nama or not no_hp or not alamat:
                    st.error("Harap lengkapi Nama, Nomor WhatsApp, dan Alamat!")
                else:
                    kode_pesanan = f"K8-{len(data['pesanan']) + 101}"
                    pesanan_baru = {
                        "kode": kode_pesanan,
                        "waktu": datetime.now().strftime("%d-%m-%Y %H:%M"),
                        "nama": nama,
                        "no_hp": no_hp,
                        "wilayah": wilayah,
                        "alamat": alamat,
                        "items": ", ".join(keranjang),
                        "total": total_akhir,
                        "metode_bayar": metode_bayar,
                        "status": "Menunggu Konfirmasi"
                    }
                    data["pesanan"].insert(0, pesanan_baru)
                    save_data(data)
                    st.session_state["pesanan_terakhir"] = pesanan_baru
                    st.balloons()

            if "pesanan_terakhir" in st.session_state:
                p_last = st.session_state["pesanan_terakhir"]
                link_wa = buat_link_wa(p_last)
                st.success(f"🎉 Pesanan **{p_last['kode']}** tersimpan! Klik tombol hijau di bawah untuk mengirim rincian ke WhatsApp Restoran:")
                st.markdown(
                    f'<a href="{link_wa}" target="_blank" class="wa-btn">📲 Kirim Pesanan ke WhatsApp Restoran</a>',
                    unsafe_allow_html=True
                )

# ==========================================
# HALAMAN 2: LACAK STATUS PESANAN
# ==========================================
elif halaman == "🔍 Lacak Pesanan":
    st.markdown("""
    <div class="hero-banner" style="background: linear-gradient(135deg, #1864AB 0%, #3BC9DB 100%);">
        <h1>🔍 Lacak Status Pengantaran</h1>
        <p>Masukkan kode pesanan Anda untuk melihat posisi masakan dan kurir secara real-time.</p>
    </div>
    """, unsafe_allow_html=True)

    kode_cari = st.text_input("Masukkan Kode Pesanan Anda (Contoh: K8-101):").strip().upper()

    if kode_cari:
        ditemukan = False
        for p in data["pesanan"]:
            if p["kode"] == kode_cari:
                ditemukan = True
                with st.container(border=True):
                    c_head1, c_head2 = st.columns([2, 1])
                    with c_head1:
                        st.markdown(f"### 🧾 Kode Pesanan: `{p['kode']}`")
                    with c_head2:
                        st.markdown(get_status_style(p["status"]), unsafe_allow_html=True)

                    st.divider()
                    st.write(f"**👤 Pemesan:** {p['nama']} ({p['no_hp']})")
                    st.write(f"**📍 Alamat Tujuan:** {p['alamat']} — *{p['wilayah']}*")
                    st.write(f"**🍽️ Menu Dipesan:** {p['items']}")
                    st.write(f"**💰 Total Tagihan:** **Rp {p['total']:,}** ({p['metode_bayar']})")
                    st.caption(f"🕒 Waktu Pemesanan: {p['waktu']}")

                    link_wa_ulang = buat_link_wa(p)
                    st.markdown(
                        f'<a href="{link_wa_ulang}" target="_blank" class="wa-btn">📲 Hubungi / Kirim Ulang ke WhatsApp Restoran</a>',
                        unsafe_allow_html=True
                    )
                break
        if not ditemukan:
            st.warning("Kode pesanan tidak ditemukan. Periksa kembali kode Anda.")

# ==========================================
# HALAMAN 3: ADMIN & KURIR
# ==========================================
elif halaman == "🔐 Admin Restoran":
    st.markdown("""
    <div class="hero-banner" style="background: linear-gradient(135deg, #2B2D42 0%, #8D99AE 100%);">
        <h1>⚙️ Dashboard Admin Restoran Kelompok 8</h1>
        <p>Kelola pesanan masuk, pantau omzet, perbarui status kurir, dan atur katalog menu.</p>
    </div>
    """, unsafe_allow_html=True)

    if "login_admin" not in st.session_state:
        st.session_state.login_admin = False

    if not st.session_state.login_admin:
        col_l, col_c, col_r = st.columns([1, 1.2, 1])
        with col_c:
            with st.form("form_login"):
                st.subheader("🔑 Login Staf / Admin")
                user = st.text_input("Username")
                pw = st.text_input("Password", type="password")
                if st.form_submit_button("Masuk ke Dashboard", type="primary", use_container_width=True):
                    if user == "admin" and pw == "kelompok8":
                        st.session_state.login_admin = True
                        st.rerun()
                    else:
                        st.error("Username atau Password salah!")
    else:
        if st.sidebar.button("🚪 Logout Admin", use_container_width=True):
            st.session_state.login_admin = False
            st.rerun()

        total_pesanan = len(data["pesanan"])
        total_omzet = sum(p["total"] for p in data["pesanan"])
        pesanan_aktif = sum(1 for p in data["pesanan"] if p["status"] != "Selesai Diterima")

        m1, m2, m3 = st.columns(3)
        m1.metric("📦 Total Pesanan", f"{total_pesanan} Transaksi")
        m2.metric("🛵 Sedang Diproses / Diantar", f"{pesanan_aktif} Pesanan")
        m3.metric("💰 Estimasi Pendapatan", f"Rp {total_omzet:,}")
        st.divider()

        tab1, tab2 = st.tabs(["📦 Kelola Pesanan Antar", "🍔 Kelola Menu & Foto"])

        with tab1:
            if not data["pesanan"]:
                st.info("Belum ada pesanan masuk.")
            else:
                opsi_status = ["Menunggu Konfirmasi", "Sedang Dimasak", "Dalam Pengantaran Kurir", "Selesai Diterima"]
                for idx, p in enumerate(data["pesanan"]):
                    with st.container(border=True):
                        c1, c2 = st.columns([2.2, 1])
                        with c1:
                            st.markdown(f"#### `{p['kode']}` — {p['nama']} (**Rp {p['total']:,}**)")
                            st.markdown(get_status_style(p["status"]), unsafe_allow_html=True)
                            st.write(f"📞 {p['no_hp']} | 📍 {p['alamat']} ({p['wilayah']})")
                            st.write(f"🍽️ **Pesanan:** {p['items']}")
                            st.caption(f"Waktu: {p['waktu']} | Pembayaran: {p['metode_bayar']}")
                        with c2:
                            idx_status = opsi_status.index(p["status"]) if p["status"] in opsi_status else 0
                            status_baru = st.selectbox("Ubah Status:", opsi_status, index=idx_status, key=f"st_{p['kode']}")
                            if st.button("Simpan Status", key=f"btn_{p['kode']}", type="primary", use_container_width=True):
                                data["pesanan"][idx]["status"] = status_baru
                                save_data(data)
                                st.success("Status diperbarui!")
                                st.rerun()

                            hp_pelanggan = p["no_hp"].strip()
                            if hp_pelanggan.startswith("0"):
                                hp_pelanggan = "62" + hp_pelanggan[1:]
                            pesan_kurir = urllib.parse.quote(
                                f"Halo Kak *{p['nama']}*, pesanan *{p['kode']}* dari Restoran Kelompok 8 berstatus: *{p['status']}*."
                            )
                            st.markdown(
                                f'<a href="https://wa.me/{hp_pelanggan}?text={pesan_kurir}" target="_blank" '
                                f'style="display:block; text-align:center; background:#25D366; color:white; '
                                f'padding:6px 10px; border-radius:8px; text-decoration:none; font-weight:700; '
                                f'font-size:13px; margin-top:8px;">💬 Kabari Pelanggan (WA)</a>',
                                unsafe_allow_html=True
                            )

        with tab2:
            col_tambah, col_edit = st.columns([1, 1.6], gap="large")
            with col_tambah:
                st.subheader("➕ Tambah Menu Baru")
                with st.form("form_menu_baru", clear_on_submit=True):
                    nama_baru = st.text_input("Nama Makanan / Minuman")
                    harga_baru = st.number_input("Harga (Rp)", min_value=1000, step=1000, value=15000)
                    kat_baru = st.selectbox("Kategori", ["Makanan", "Minuman", "Paket Hemat"])
                    foto_baru = st.file_uploader("Upload Foto Makanan (JPG/PNG)", type=["jpg", "jpeg", "png"])

                    if st.form_submit_button("Tambah ke Daftar Menu", type="primary", use_container_width=True):
                        if nama_baru:
                            path_foto = simpan_gambar(foto_baru)
                            id_baru = max([m["id"] for m in data["menu"]], default=0) + 1
                            data["menu"].append({
                                "id": id_baru,
                                "nama": nama_baru,
                                "harga": int(harga_baru),
                                "kategori": kat_baru,
                                "tersedia": True,
                                "gambar": path_foto
                            })
                            save_data(data)
                            st.success(f"Menu '{nama_baru}' berhasil ditambahkan!")
                            st.rerun()
                        else:
                            st.error("Nama menu wajib diisi!")

            with col_edit:
                st.subheader("✏️ Edit Harga, Stok & Foto Menu")
                for idx, m in enumerate(data["menu"]):
                    with st.container(border=True):
                        ec_img, ec_detail = st.columns([1, 2.5], vertical_alignment="center")

                        with ec_img:
                            path_gbr = m.get("gambar", "")
                            gbr_ok = False
                            if path_gbr and os.path.exists(path_gbr) and os.path.getsize(path_gbr) > 0:
                                try:
                                    st.image(path_gbr, use_container_width=True)
                                    gbr_ok = True
                                except Exception:
                                    gbr_ok = False
                            if not gbr_ok:
                                st.caption("📷 Tanpa foto")

                        with ec_detail:
                            st.markdown(f"**{m['nama']}** {get_badge_html(m['kategori'])}", unsafe_allow_html=True)
                            c_hrg, c_stk = st.columns([1.5, 1])
                            with c_hrg:
                                harga_edit = st.number_input("Harga (Rp)", value=m["harga"], step=1000, key=f"hrg_{m['id']}")
                            with c_stk:
                                st.write("")
                                stok_edit = st.checkbox("Tersedia", value=m["tersedia"], key=f"stk_{m['id']}")

                            foto_ganti = st.file_uploader("Ganti Foto (Opsional)", type=["jpg", "jpeg", "png"], key=f"gbr_{m['id']}")

                            if st.button("Simpan Perubahan", key=f"upd_{m['id']}", use_container_width=True):
                                data["menu"][idx]["harga"] = int(harga_edit)
                                data["menu"][idx]["tersedia"] = stok_edit
                                if foto_ganti is not None:
                                    foto_lama = data["menu"][idx].get("gambar", "")
                                    if foto_lama and os.path.exists(foto_lama):
                                        os.remove(foto_lama)
                                    data["menu"][idx]["gambar"] = simpan_gambar(foto_ganti)
                                save_data(data)
                                st.success("Menu & foto diperbarui!")
                                st.rerun()
