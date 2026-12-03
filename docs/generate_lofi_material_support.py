# -*- coding: utf-8 -*-
"""
Generator Lo-Fi Wireframe Khusus Halaman Material Support (Aksara Jawa, Tembang Macapat,
Pewayangan, Kawruh Basa, Kamus Kosakata, Kalender Pembelajaran, Translator Jawa, & Bank Soal)
untuk Sisi PENGAJAR dan Sisi ADMIN.
Disimpan di file terpisah (figma_lofi_material_support.html) agar tidak mengganggu file Lo-Fi utama.
"""

def sidebar_sketch(active_label="Aksara Jawa", role="Pengajar"):
    if role == "Pengajar":
        menus = [
            "Kelola Kelas",
            "Buat Kelas Baru",
            "Bank Soal",
            "Kalender Pembelajaran",
            "Aksara Jawa",
            "Tembang Macapat",
            "Pewayangan",
            "Kawruh Basa",
            "Kamus Kosakata",
            "Translator Jawa",
        ]
    else:  # Admin
        menus = [
            "Dashboard Admin",
            "Kelola Pengajar",
            "Kelola Pelajar",
            "Log Aktivitas",
            "Kelola Ruang Kelas",
            "Bank Soal",
            "Kalender",
            "Aksara Jawa",
            "Tembang Macapat",
            "Pewayangan",
            "Kawruh Basa",
            "Kamus Kosakata",
            "Translator Jawa",
        ]

    items_html = ""
    for m in menus:
        is_active = (active_label.lower() == m.lower()) or (active_label.lower() in m.lower())
        if is_active:
            items_html += f'<div class="sketch-box p-2 text-center font-bold text-xs">[Aktif] {m}</div>\n'
        else:
            items_html += f'<div class="sketch-box p-2 text-center text-xs">{m}</div>\n'

    return f"""
    <div class="w-56 border-r-2 border-black p-4 flex flex-col justify-between shrink-0">
        <div class="space-y-3">
            <div class="sketch-box p-2.5 text-center font-bold text-sm">Logo BasaKula</div>
            <div class="text-xs text-center border-b border-black pb-1.5 font-bold">Menu Sidebar {role}</div>
            <div class="space-y-1.5">
                {items_html}
            </div>
        </div>
        <div class="sketch-box p-2 text-center text-xs mt-4 font-bold">
            Akun {role} (Profil & Logout)
        </div>
    </div>
    """


def topbar_sketch(title="Judul Halaman", role="Pengajar"):
    return f"""
    <div class="border-b-2 border-black p-4 flex justify-between items-center">
        <div class="font-bold text-base">{title}</div>
        <div class="flex gap-2">
            <div class="sketch-box px-3 py-1 text-xs">Tutorial</div>
            <div class="sketch-box px-3 py-1 text-xs">Notifikasi</div>
            <div class="sketch-box px-3 py-1 text-xs font-bold">Profil {role}</div>
        </div>
    </div>
    """


def build_desktop_screen(screen_id, code, title, role, body_html, active_menu="Aksara Jawa"):
    role_attr = "teacher" if role == "Pengajar" else "admin"

    inner = f"""
    <div class="sketch-frame flex min-h-[600px] bg-white">
        {sidebar_sketch(active_menu, role)}
        <div class="flex-1 flex flex-col">
            {topbar_sketch(title, role)}
            <div class="p-6 flex-1 flex flex-col gap-4">
                {body_html}
            </div>
        </div>
    </div>
    """

    return f"""
    <section id="{screen_id}" class="wf-screen space-y-2" data-role="{role_attr}">
        <div class="flex justify-between items-center border-b-2 border-black pb-1 text-sm">
            <span class="font-bold">{code} — {title}</span>
            <span class="font-bold">Peran: {role}</span>
        </div>
        {inner}
    </section>
    """


def build_material_support_screens_for_role(role="Pengajar", prefix="MS-G"):
    screens = []
    id_prefix = prefix.lower().replace("-", "")

    # 1. Kelola Modul Aksara Jawa (Katalog & CRUD)
    screens.append(build_desktop_screen(
        f"wf-{id_prefix}01", f"{prefix}01", f"Kelola Modul Aksara Jawa ({role})", role,
        f"""
        <div class="sketch-box p-4 flex justify-between items-center">
            <div>
                <div class="font-bold text-sm">Manajemen Materi Aksara Jawa ({role})</div>
                <div class="text-xs">Kelola data Carakan (Nglegena), Pasangan, Sandhangan, Aksara Murda, Swara, & Angka Jawa</div>
            </div>
            <div class="sketch-box px-4 py-2 text-xs font-bold">+ Tambah Aksara Baru</div>
        </div>
        <div class="flex gap-3">
            <div class="sketch-box p-2.5 flex-1 text-xs">Input Cari Aksara Jawa (Nama / Latin / Kategori)</div>
            <div class="sketch-box px-4 py-2.5 text-xs font-bold">Filter Kategori: Nglegena / Pasangan / Sandhangan / Angka</div>
        </div>
        <div class="grid grid-cols-5 gap-3 flex-1">
            """ + "".join([
                f'''<div class="sketch-box p-3 flex flex-col items-center justify-between gap-2 text-center">
                    <div class="sketch-box w-14 h-14 flex items-center justify-center font-bold">Simbol {i}</div>
                    <div class="text-xs font-bold">Aksara Ke-{i}</div>
                    <div class="text-[11px]">Pasangan & Audio</div>
                    <div class="flex gap-1 w-full text-[10px]">
                        <div class="sketch-box py-1 flex-1 font-bold">Edit</div>
                        <div class="sketch-box py-1 flex-1">Hapus</div>
                    </div>
                </div>''' for i in range(1, 11)
            ]) + """
        </div>
        """,
        active_menu="Aksara Jawa"
    ))

    # 2. Form Tambah / Edit Materi Aksara Jawa
    screens.append(build_desktop_screen(
        f"wf-{id_prefix}02", f"{prefix}02", f"Form Tambah / Edit Materi Aksara Jawa ({role})", role,
        f"""
        <div class="sketch-box px-4 py-1.5 w-52 text-center text-xs">&lt; Kembali ke Katalog Aksara Jawa</div>
        <div class="sketch-box p-6 space-y-4 flex-1">
            <div class="font-bold border-b border-black pb-2">Form Input / Edit Data Aksara Jawa ({role})</div>
            <div class="grid grid-cols-2 gap-4 text-xs">
                <div class="space-y-1">
                    <div class="font-bold">Nama Latin Aksara (Contoh: Ha, Na, Ca, Ra, Ka)</div>
                    <div class="sketch-box p-3">Input Nama Aksara</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Kategori Aksara</div>
                    <div class="sketch-box p-3">Dropdown Pilih Kategori (Nglegena / Pasangan / Sandhangan / Murda / Angka)</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Simbol Karakter Aksara Jawa</div>
                    <div class="sketch-box p-3">Input Simbol Aksara (Contoh: ꦲ)</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Simbol Pasangan Aksara</div>
                    <div class="sketch-box p-3">Input Simbol Pasangan & Cara Penulisan</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Contoh Penggunaan Kata & Kalimat</div>
                    <div class="sketch-box p-4">Textarea Contoh Kata Aksara Jawa & Arti Bahasa Indonesia</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">File Audio Pelafalan & Gambar Panduan Goresan</div>
                    <div class="sketch-box p-4 text-center">Area Upload File Audio (MP3/WAV) & Gambar Ilustrasi</div>
                </div>
            </div>
            <div class="border-t border-black pt-4 flex justify-end gap-3 text-xs">
                <div class="sketch-box px-4 py-2">Batal</div>
                <div class="sketch-box px-5 py-2 font-bold">Simpan Materi Aksara Jawa</div>
            </div>
        </div>
        """,
        active_menu="Aksara Jawa"
    ))

    # 3. Kelola Modul Tembang Macapat (Katalog & CRUD)
    screens.append(build_desktop_screen(
        f"wf-{id_prefix}03", f"{prefix}03", f"Kelola Modul Tembang Macapat ({role})", role,
        f"""
        <div class="sketch-box p-4 flex justify-between items-center">
            <div>
                <div class="font-bold text-sm">Manajemen Materi Tembang Macapat ({role})</div>
                <div class="text-xs">Kelola 11 Pupuh Macapat (Maskumambang, Mijil, Sinom, Kinanthi, Asmarandana, Gambuh, Dhandhanggula, Durma, Pangkur, Megatruh, Pocung)</div>
            </div>
            <div class="sketch-box px-4 py-2 text-xs font-bold">+ Tambah Pupuh / Materi Macapat</div>
        </div>
        <div class="flex gap-3">
            <div class="sketch-box p-2.5 flex-1 text-xs">Input Cari Nama Pupuh / Watak Tembang Macapat</div>
            <div class="sketch-box px-4 py-2.5 text-xs font-bold">Filter Urutan Pupuh Macapat</div>
        </div>
        <div class="grid grid-cols-3 gap-4 flex-1">
            """ + "".join([
                f'''<div class="sketch-box p-4 flex flex-col justify-between gap-2">
                    <div class="space-y-2">
                        <div class="font-bold border-b border-black pb-1">Pupuh Macapat {i}</div>
                        <div class="sketch-box p-2 text-xs">Guru Gatra, Guru Wilangan, & Guru Lagu</div>
                        <div class="sketch-box p-2 text-xs">Watak, Filosofi, Contoh Cakepan (Lirik), & Audio</div>
                    </div>
                    <div class="flex gap-2 text-xs pt-1">
                        <div class="sketch-box p-2 flex-1 text-center font-bold">Detail & Audio</div>
                        <div class="sketch-box p-2 text-center font-bold">Edit</div>
                        <div class="sketch-box p-2 text-center">Hapus</div>
                    </div>
                </div>''' for i in range(1, 7)
            ]) + """
        </div>
        """,
        active_menu="Tembang Macapat"
    ))

    # 4. Form Tambah / Edit Materi Tembang Macapat
    screens.append(build_desktop_screen(
        f"wf-{id_prefix}04", f"{prefix}04", f"Form Tambah / Edit Materi Tembang Macapat ({role})", role,
        f"""
        <div class="sketch-box px-4 py-1.5 w-56 text-center text-xs">&lt; Kembali ke Katalog Tembang Macapat</div>
        <div class="sketch-box p-6 space-y-4 flex-1">
            <div class="font-bold border-b border-black pb-2">Form Input / Edit Pupuh Tembang Macapat ({role})</div>
            <div class="grid grid-cols-3 gap-4 text-xs">
                <div class="space-y-1">
                    <div class="font-bold">Nama Pupuh Tembang</div>
                    <div class="sketch-box p-3">Input Nama Tembang (Contoh: Pocung / Kinanthi)</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Jumlah Guru Gatra (Baris per Bait)</div>
                    <div class="sketch-box p-3">Input Angka Guru Gatra (Contoh: 4 Gatra)</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Aturan Guru Wilangan & Guru Lagu</div>
                    <div class="sketch-box p-3">Input Pola (Contoh: 12u, 6a, 8i, 12a)</div>
                </div>
            </div>
            <div class="grid grid-cols-2 gap-4 text-xs">
                <div class="space-y-1">
                    <div class="font-bold">Watak & Makna Filosofis Tembang</div>
                    <div class="sketch-box p-5">Textarea Penjelasan Watak & Filosofi Kehidupan</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Teks Cakepan (Lirik Bahasa Jawa) & Terjemahan Indonesia</div>
                    <div class="sketch-box p-5">Textarea Bait Tembang Macapat & Artinya</div>
                </div>
            </div>
            <div class="sketch-box p-4 text-center text-xs">
                Area Upload Rekaman Audio Tembang (MP3/WAV) & Tautan Video Pembelajaran
            </div>
            <div class="border-t border-black pt-4 flex justify-end gap-3 text-xs">
                <div class="sketch-box px-4 py-2">Batal</div>
                <div class="sketch-box px-5 py-2 font-bold">Simpan Materi Tembang Macapat</div>
            </div>
        </div>
        """,
        active_menu="Tembang Macapat"
    ))

    # 5. Kelola Modul Pewayangan (Katalog & CRUD)
    screens.append(build_desktop_screen(
        f"wf-{id_prefix}05", f"{prefix}05", f"Kelola Modul Pewayangan ({role})", role,
        f"""
        <div class="sketch-box p-4 flex justify-between items-center">
            <div>
                <div class="font-bold text-sm">Manajemen Materi Tokoh & Kisah Pewayangan ({role})</div>
                <div class="text-xs">Kelola ensiklopedia tokoh wayang (Pandawa, Kurawa, Punakawan, Ramayana, Dewa, & Kesatria)</div>
            </div>
            <div class="sketch-box px-4 py-2 text-xs font-bold">+ Tambah Tokoh Wayang Baru</div>
        </div>
        <div class="flex gap-3">
            <div class="sketch-box p-2.5 flex-1 text-xs">Input Cari Nama Tokoh Wayang / Kesatrian / Pusaka</div>
            <div class="sketch-box px-4 py-2.5 text-xs font-bold">Filter Golongan: Semua / Pandawa / Kurawa / Punakawan / Ramayana</div>
        </div>
        <div class="grid grid-cols-4 gap-4 flex-1">
            """ + "".join([
                f'''<div class="sketch-box p-4 flex flex-col items-center justify-between gap-2 text-center">
                    <div class="sketch-box w-24 h-28 flex items-center justify-center text-xs">Gambar Wayang {i}</div>
                    <div class="font-bold text-sm">Tokoh Wayang {i}</div>
                    <div class="text-xs">Golongan & Kesatrian</div>
                    <div class="flex gap-1.5 w-full text-xs">
                        <div class="sketch-box py-1.5 flex-1 font-bold">Detail</div>
                        <div class="sketch-box py-1.5 flex-1 font-bold">Edit</div>
                        <div class="sketch-box py-1.5 flex-1">Hapus</div>
                    </div>
                </div>''' for i in range(1, 5)
            ]) + """
        </div>
        """,
        active_menu="Pewayangan"
    ))

    # 6. Form Tambah / Edit Materi Pewayangan
    screens.append(build_desktop_screen(
        f"wf-{id_prefix}06", f"{prefix}06", f"Form Tambah / Edit Tokoh Pewayangan ({role})", role,
        f"""
        <div class="sketch-box px-4 py-1.5 w-52 text-center text-xs">&lt; Kembali ke Katalog Pewayangan</div>
        <div class="sketch-box p-6 space-y-4 flex-1">
            <div class="font-bold border-b border-black pb-2">Form Input / Edit Data Tokoh Pewayangan ({role})</div>
            <div class="grid grid-cols-2 gap-4 text-xs">
                <div class="space-y-1">
                    <div class="font-bold">Nama Tokoh Wayang & Nama Lain (Dasawanda)</div>
                    <div class="sketch-box p-3">Input Nama Tokoh (Contoh: Werkudara / Bima)</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Golongan / Kelompok Wayang</div>
                    <div class="sketch-box p-3">Dropdown Pilih Golongan (Pandawa / Kurawa / Punakawan / Ramayana)</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Kerajaan / Kesatrian Tempat Tinggal</div>
                    <div class="sketch-box p-3">Input Nama Kesatrian (Contoh: Jodhipati)</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Senjata / Pusaka & Aji-Aji Andalan</div>
                    <div class="sketch-box p-3">Input Pusaka (Contoh: Kuku Pancanaka, Gada Rujakpala)</div>
                </div>
            </div>
            <div class="grid grid-cols-2 gap-4 text-xs">
                <div class="space-y-1">
                    <div class="font-bold">Silsilah Keluarga, Watak, & Nilai Moral Keteladanan</div>
                    <div class="sketch-box p-5">Textarea Watak Tokoh & Pesan Budi Pekerti</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Ringkasan Cerita / Lakon Terkenal & Upload Gambar Wayang</div>
                    <div class="sketch-box p-5 text-center">Textarea Kisah Lakon + Area Upload Gambar Ilustrasi Wayang</div>
                </div>
            </div>
            <div class="border-t border-black pt-4 flex justify-end gap-3 text-xs">
                <div class="sketch-box px-4 py-2">Batal</div>
                <div class="sketch-box px-5 py-2 font-bold">Simpan Data Tokoh Wayang</div>
            </div>
        </div>
        """,
        active_menu="Pewayangan"
    ))

    # 7. Kelola Modul Kawruh Basa (Katalog & CRUD)
    screens.append(build_desktop_screen(
        f"wf-{id_prefix}07", f"{prefix}07", f"Kelola Modul Kawruh Basa ({role})", role,
        f"""
        <div class="sketch-box p-4 flex justify-between items-center">
            <div>
                <div class="font-bold text-sm">Manajemen Materi Kawruh Basa Jawa ({role})</div>
                <div class="text-xs">Kelola materi Paribasan, Bebasan, Saloka, Pepindhan, Cangkriman, Wangsalan, & Dasanama</div>
            </div>
            <div class="sketch-box px-4 py-2 text-xs font-bold">+ Tambah Materi Kawruh Basa</div>
        </div>
        <div class="flex justify-between items-center gap-3">
            <div class="flex gap-2 text-xs">
                <div class="sketch-box px-3 py-2 font-bold">[Aktif] Paribasan</div>
                <div class="sketch-box px-3 py-2">Bebasan</div>
                <div class="sketch-box px-3 py-2">Saloka</div>
                <div class="sketch-box px-3 py-2">Pepindhan</div>
                <div class="sketch-box px-3 py-2">Cangkriman</div>
            </div>
            <div class="sketch-box p-2 w-72 text-xs">Input Cari Ungkapan / Peribahasa Jawa</div>
        </div>
        <div class="grid grid-cols-2 gap-4 flex-1">
            """ + "".join([
                f'''<div class="sketch-box p-4 flex flex-col justify-between space-y-2">
                    <div class="space-y-1">
                        <div class="flex justify-between items-center border-b border-black pb-1">
                            <span class="font-bold text-sm">Ungkapan Kawruh Basa {i}</span>
                            <span class="sketch-box px-2 py-0.5 text-[10px]">Kategori</span>
                        </div>
                        <div class="sketch-box p-2.5 text-xs">Arti Bahasa Jawa & Bahasa Indonesia</div>
                        <div class="sketch-box p-2 text-xs">Contoh Penerapan dalam Kalimat</div>
                    </div>
                    <div class="flex justify-end gap-2 text-xs pt-1">
                        <div class="sketch-box px-3 py-1 font-bold">Edit Materi</div>
                        <div class="sketch-box px-3 py-1">Hapus</div>
                    </div>
                </div>''' for i in range(1, 5)
            ]) + """
        </div>
        """,
        active_menu="Kawruh Basa"
    ))

    # 8. Form Tambah / Edit Materi Kawruh Basa
    screens.append(build_desktop_screen(
        f"wf-{id_prefix}08", f"{prefix}08", f"Form Tambah / Edit Materi Kawruh Basa ({role})", role,
        f"""
        <div class="sketch-box px-4 py-1.5 w-52 text-center text-xs">&lt; Kembali ke Modul Kawruh Basa</div>
        <div class="sketch-box p-6 space-y-4 flex-1">
            <div class="font-bold border-b border-black pb-2">Form Input / Edit Materi Kawruh Basa ({role})</div>
            <div class="grid grid-cols-2 gap-4 text-xs">
                <div class="space-y-1">
                    <div class="font-bold">Kategori Kawruh Basa</div>
                    <div class="sketch-box p-3">Dropdown Pilih Kategori (Paribasan / Bebasan / Saloka / Pepindhan / Cangkriman / Dasanama)</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Teks Ungkapan / Peribahasa Jawa</div>
                    <div class="sketch-box p-3">Input Ungkapan Jawa (Contoh: Adigang, Adigung, Adiguna)</div>
                </div>
            </div>
            <div class="grid grid-cols-2 gap-4 text-xs">
                <div class="space-y-1">
                    <div class="font-bold">Makna / Tegese (Penjelasan Bahasa Jawa & Indonesia)</div>
                    <div class="sketch-box p-6">Textarea Arti dan Penjelasan Makna Ungkapan</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Contoh Kalimat (Tuladha Ukara)</div>
                    <div class="sketch-box p-6">Textarea Contoh Penggunaan Ungkapan dalam Kalimat Sehari-hari</div>
                </div>
            </div>
            <div class="border-t border-black pt-4 flex justify-end gap-3 text-xs">
                <div class="sketch-box px-4 py-2">Batal</div>
                <div class="sketch-box px-5 py-2 font-bold">Simpan Materi Kawruh Basa</div>
            </div>
        </div>
        """,
        active_menu="Kawruh Basa"
    ))

    # 9. Kelola Kamus Kosakata Bahasa Jawa (Katalog & CRUD)
    screens.append(build_desktop_screen(
        f"wf-{id_prefix}09", f"{prefix}09", f"Kelola Kamus Kosakata Bahasa Jawa ({role})", role,
        f"""
        <div class="sketch-box p-4 flex justify-between items-center">
            <div>
                <div class="font-bold text-sm">Manajemen Kamus Kosakata Unggah-Ungguh Basa ({role})</div>
                <div class="text-xs">Kelola database kosakata Bahasa Indonesia, Jawa Ngoko, Krama Madya, Krama Inggil, & Audio Pelafalan</div>
            </div>
            <div class="flex gap-2 text-xs">
                <div class="sketch-box px-3 py-2">Impor / Ekspor Kosakata</div>
                <div class="sketch-box px-4 py-2 font-bold">+ Tambah Kata Baru</div>
            </div>
        </div>
        <div class="flex gap-3">
            <div class="sketch-box p-2.5 flex-1 text-xs">Input Cari Kata (Bahasa Indonesia / Ngoko / Krama)</div>
            <div class="sketch-box px-4 py-2.5 text-xs font-bold">Filter Jenis Kata (Kata Kerja / Benda / Sifat / Angka / Anggota Tubuh)</div>
        </div>
        <div class="sketch-box p-4 space-y-2 flex-1">
            <div class="grid grid-cols-6 gap-2 sketch-box p-2.5 font-bold text-center text-xs">
                <div>Bahasa Indonesia</div>
                <div>Jawa Ngoko</div>
                <div>Krama Madya</div>
                <div>Krama Inggil (Halus)</div>
                <div>Audio Lafal</div>
                <div>Aksi {role}</div>
            </div>
            """ + "".join([
                f'''<div class="grid grid-cols-6 gap-2 sketch-box p-2.5 text-center text-xs items-center">
                    <div>Kata Indonesia {i}</div>
                    <div>Kata Ngoko {i}</div>
                    <div>Kata Krama {i}</div>
                    <div>Kata Krama Inggil {i}</div>
                    <div>[Putar Audio]</div>
                    <div>[Edit] [Hapus]</div>
                </div>''' for i in range(1, 6)
            ]) + """
        </div>
        """,
        active_menu="Kamus Kosakata"
    ))

    # 10. Form Tambah / Edit Entri Kamus Kosakata
    screens.append(build_desktop_screen(
        f"wf-{id_prefix}10", f"{prefix}10", f"Form Tambah / Edit Kosakata Bahasa Jawa ({role})", role,
        f"""
        <div class="sketch-box px-4 py-1.5 w-52 text-center text-xs">&lt; Kembali ke Kamus Kosakata</div>
        <div class="sketch-box p-6 space-y-4 flex-1">
            <div class="font-bold border-b border-black pb-2">Form Input / Edit Entri Kamus Kosakata ({role})</div>
            <div class="grid grid-cols-2 gap-4 text-xs">
                <div class="space-y-1">
                    <div class="font-bold">Kata Bahasa Indonesia</div>
                    <div class="sketch-box p-3">Input Kata Bahasa Indonesia (Contoh: Makan)</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Kategori / Kelas Kata</div>
                    <div class="sketch-box p-3">Dropdown Kategori (Kata Kerja / Kata Benda / Kata Sifat / Sapaan)</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Kosakata Jawa Ngoko</div>
                    <div class="sketch-box p-3">Input Kata Ngoko (Contoh: Mangan)</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Kosakata Jawa Krama Madya</div>
                    <div class="sketch-box p-3">Input Kata Krama Madya (Contoh: Nedha)</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Kosakata Jawa Krama Inggil (Halus)</div>
                    <div class="sketch-box p-3">Input Kata Krama Inggil (Contoh: Dhahar)</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Aksara Jawa & Audio Pelafalan (Opsional)</div>
                    <div class="sketch-box p-3">Input Aksara Jawa + Upload File Suara (MP3)</div>
                </div>
            </div>
            <div class="space-y-1 text-xs">
                <div class="font-bold">Contoh Kalimat Penggunaan (Ngoko & Krama)</div>
                <div class="sketch-box p-4">Textarea Contoh Kalimat untuk Memudahkan Pemahaman Pelajar</div>
            </div>
            <div class="border-t border-black pt-4 flex justify-end gap-3 text-xs">
                <div class="sketch-box px-4 py-2">Batal</div>
                <div class="sketch-box px-5 py-2 font-bold">Simpan ke Kamus Kosakata</div>
            </div>
        </div>
        """,
        active_menu="Kamus Kosakata"
    ))

    # 11. Kalender Pembelajaran (Pengajar / Admin)
    cal_menu = "Kalender Pembelajaran" if role == "Pengajar" else "Kalender"
    screens.append(build_desktop_screen(
        f"wf-{id_prefix}11", f"{prefix}11", f"Kalender Pembelajaran & Manajemen Jadwal ({role})", role,
        f"""
        <div class="flex justify-between items-center">
            <div class="sketch-box px-4 py-2 font-bold text-xs">&lt; Navigasi Bulan & Tahun Kalender &gt;</div>
            <div class="flex gap-2 text-xs">
                <div class="sketch-box px-4 py-2 font-bold">+ Tambah Agenda / Jadwal Kelas</div>
                <div class="sketch-box px-3 py-2">Filter Kelas</div>
                <div class="sketch-box px-3 py-2">Ekspor Jadwal (PDF)</div>
            </div>
        </div>
        <div class="grid grid-cols-3 gap-4 flex-1">
            <div class="col-span-2 grid grid-cols-7 gap-1.5">
                <div class="sketch-box p-2 text-center font-bold text-xs">Sen</div>
                <div class="sketch-box p-2 text-center font-bold text-xs">Sel</div>
                <div class="sketch-box p-2 text-center font-bold text-xs">Rab</div>
                <div class="sketch-box p-2 text-center font-bold text-xs">Kam</div>
                <div class="sketch-box p-2 text-center font-bold text-xs">Jum</div>
                <div class="sketch-box p-2 text-center font-bold text-xs">Sab</div>
                <div class="sketch-box p-2 text-center font-bold text-xs">Min</div>
                """ + "".join([
                    f'<div class="sketch-box p-2 text-center text-xs flex flex-col justify-between"><span>{i}</span>' +
                    ('<span class="sketch-box px-1 text-[9px] font-bold">Tenggat</span>' if i in (5, 12, 19) else '') +
                    '</div>' for i in range(1, 22)
                ]) + """
            </div>
            <div class="sketch-box p-4 space-y-3 flex flex-col justify-between">
                <div class="space-y-2">
                    <div class="font-bold border-b border-black pb-1.5 text-sm">Daftar Agenda & Tenggat Kelas</div>
                    <div class="sketch-box p-2.5 text-xs space-y-1">
                        <div class="font-bold">5 Nov — Batas Tugas Aksara Jawa</div>
                        <div>Kelas XI IPA 1 • [Edit / Hapus]</div>
                    </div>
                    <div class="sketch-box p-2.5 text-xs space-y-1">
                        <div class="font-bold">12 Nov — Evaluasi Kuis Minggu 2</div>
                        <div>Kelas XI IPA 2 • [Edit / Hapus]</div>
                    </div>
                </div>
                <div class="sketch-box p-3 text-center text-xs font-bold">Sinkronisasi Otomatis dengan Tugas & Kuis Kelas</div>
            </div>
        </div>
        """,
        active_menu=cal_menu
    ))

    # 12. Translator Bahasa Jawa (Pengajar / Admin)
    screens.append(build_desktop_screen(
        f"wf-{id_prefix}12", f"{prefix}12", f"Translator Bahasa Jawa — Indonesia, Ngoko, & Krama ({role})", role,
        f"""
        <div class="sketch-box p-3 flex justify-between items-center">
            <div class="font-bold text-sm">Bahasa Asal: Bahasa Indonesia</div>
            <div class="sketch-box px-3 py-1 text-xs font-bold">&lt;-&gt; Tukar Arah Bahasa</div>
            <div class="flex gap-2 text-xs">
                <span class="sketch-box px-3 py-1 font-bold">[Aktif] Jawa Ngoko</span>
                <span class="sketch-box px-3 py-1">Jawa Krama Halus</span>
            </div>
        </div>
        <div class="grid grid-cols-2 gap-5 flex-1">
            <div class="sketch-box p-4 flex flex-col justify-between">
                <div class="font-bold border-b border-black pb-2 text-sm">Kotak Input Teks Sumber</div>
                <div class="py-10 text-center text-xs">Area Ketik Kalimat Bahasa Indonesia / Jawa untuk Diterjemahkan</div>
                <div class="flex justify-between items-center border-t border-black pt-2 text-xs">
                    <div class="flex gap-2">
                        <span class="sketch-box px-3 py-1">Suara Input</span>
                        <span class="sketch-box px-3 py-1">Hapus Teks</span>
                    </div>
                    <span class="sketch-box px-4 py-1.5 font-bold">Tombol Terjemahkan</span>
                </div>
            </div>
            <div class="sketch-box p-4 flex flex-col justify-between">
                <div class="font-bold border-b border-black pb-2 text-sm">Kotak Hasil Terjemahan (Ngoko / Krama Halus)</div>
                <div class="py-10 text-center text-xs">Area Output Hasil Terjemahan Bahasa Jawa</div>
                <div class="flex justify-between items-center border-t border-black pt-2 text-xs">
                    <span>Label Ragam Terjemahan</span>
                    <div class="flex gap-2">
                        <span class="sketch-box px-3 py-1">Putar Suara</span>
                        <span class="sketch-box px-3 py-1 font-bold">Salin Hasil</span>
                    </div>
                </div>
            </div>
        </div>
        """,
        active_menu="Translator Jawa"
    ))

    return screens


def generate_material_support_file():
    teacher_screens = build_material_support_screens_for_role(role="Pengajar", prefix="MS-G")
    admin_screens = build_material_support_screens_for_role(role="Admin", prefix="MS-A")

    # Tambahkan juga Bank Soal sisi Admin sebagai MS-A13 agar seluruh menu sidebar Admin lengkap
    admin_screens.append(build_desktop_screen(
        "wf-msa13", "MS-A13", "Kelola Bank Soal Global (Admin)", "Admin",
        """
        <div class="flex justify-between items-center gap-3">
            <div class="sketch-box p-2.5 flex-1 text-xs">Input Cari Pertanyaan Soal / Materi / Pembuat Soal</div>
            <div class="sketch-box px-4 py-2.5 text-xs font-bold">+ Tambah Butir Soal Baru (Admin)</div>
        </div>
        <div class="grid grid-cols-2 gap-4 flex-1">
            <div class="sketch-box p-4 space-y-2">
                <div class="font-bold border-b border-black pb-1.5 text-sm">Daftar Butir Soal di Bank Soal</div>
                <div class="sketch-box p-3 flex justify-between items-center text-xs">
                    <div>
                        <div class="font-bold">Soal 1: Aksara Jawa & Sandhangan</div>
                        <div>Pilihan A-D • Kunci: B • Poin: 10</div>
                    </div>
                    <div>[Edit] [Hapus]</div>
                </div>
                <div class="sketch-box p-3 flex justify-between items-center text-xs">
                    <div>
                        <div class="font-bold">Soal 2: Guru Wilangan & Guru Lagu Macapat</div>
                        <div>Pilihan A-D • Kunci: A • Poin: 10</div>
                    </div>
                    <div>[Edit] [Hapus]</div>
                </div>
            </div>
            <div class="sketch-box p-4 space-y-2">
                <div class="font-bold border-b border-black pb-1.5 text-sm">Form Tambah / Edit Butir Soal (Admin)</div>
                <div class="sketch-box p-3 text-xs">Textarea Teks Pertanyaan Soal & Upload Gambar (Opsional)</div>
                <div class="sketch-box p-3 text-xs">Input Opsi Jawaban A, B, C, D & Pilihan Kunci Jawaban Benar</div>
                <div class="sketch-box p-3 text-xs">Textarea Penjelasan Pembahasan Soal</div>
                <div class="sketch-box p-2.5 text-center text-xs font-bold">Simpan Soal ke Bank Soal</div>
            </div>
        </div>
        """,
        active_menu="Bank Soal"
    ))

    # Bagian 3: Bookmark Materi & Translator Bahasa Jawa (Versi Mobile)
    mobile_bookmark_html = """
    <div id="wf-m17" class="wf-screen space-y-2" data-role="mobile">
        <div class="text-center font-bold text-sm border-b-2 border-black pb-1">
            M-17 — Bookmark Materi Tersimpan (Pelajar Mobile)
        </div>
        <div class="sketch-frame w-[320px] min-h-[560px] mx-auto bg-white flex flex-col justify-between p-4">
            <div>
                <div class="border-b-2 border-black pb-2 mb-3 flex justify-between items-center text-xs font-bold">
                    <span class="sketch-box px-2 py-0.5">[=] Menu Pelajar</span>
                    <span>Bookmark Saya</span>
                    <span class="sketch-box px-2 py-0.5">Profil</span>
                </div>
                <div class="space-y-3 text-xs">
                    <div class="sketch-box p-2 text-center">Input Cari Materi di Bookmark</div>
                    <div class="grid grid-cols-2 gap-1.5 text-center text-[11px]">
                        <div class="sketch-box py-1.5 font-bold">[Aktif] Semua</div>
                        <div class="sketch-box py-1.5">Aksara Jawa</div>
                        <div class="sketch-box py-1.5">Tembang Macapat</div>
                        <div class="sketch-box py-1.5">Wayang &amp; Kawruh</div>
                    </div>
                    <div class="sketch-box p-3 space-y-2">
                        <div class="flex justify-between items-center border-b border-black pb-1">
                            <span class="font-bold">Item Bookmark 1 (Aksara Jawa)</span>
                            <span class="sketch-box px-1.5 py-0.5 text-[10px]">Tersimpan</span>
                        </div>
                        <div>Ringkasan Materi Aksara Ha - Na - Ca - Ra - Ka</div>
                        <div class="flex gap-2 pt-1">
                            <div class="sketch-box py-1.5 flex-1 text-center font-bold">Buka Materi</div>
                            <div class="sketch-box py-1.5 px-2 text-center">Hapus</div>
                        </div>
                    </div>
                    <div class="sketch-box p-3 space-y-2">
                        <div class="flex justify-between items-center border-b border-black pb-1">
                            <span class="font-bold">Item Bookmark 2 (Macapat)</span>
                            <span class="sketch-box px-1.5 py-0.5 text-[10px]">Tersimpan</span>
                        </div>
                        <div>Pupuh Pocung &amp; Kinanthi (Aturan Guru Lagu)</div>
                        <div class="flex gap-2 pt-1">
                            <div class="sketch-box py-1.5 flex-1 text-center font-bold">Buka Materi</div>
                            <div class="sketch-box py-1.5 px-2 text-center">Hapus</div>
                        </div>
                    </div>
                    <div class="sketch-box p-3 space-y-2">
                        <div class="flex justify-between items-center border-b border-black pb-1">
                            <span class="font-bold">Item Bookmark 3 (Pewayangan)</span>
                            <span class="sketch-box px-1.5 py-0.5 text-[10px]">Tersimpan</span>
                        </div>
                        <div>Kisah Tokoh Pandawa &amp; Punakawan</div>
                        <div class="flex gap-2 pt-1">
                            <div class="sketch-box py-1.5 flex-1 text-center font-bold">Buka Materi</div>
                            <div class="sketch-box py-1.5 px-2 text-center">Hapus</div>
                        </div>
                    </div>
                </div>
            </div>
            <div class="border-t-2 border-black pt-2 mt-4 text-center text-xs">
                Footer Mobile Pelajar
            </div>
        </div>
    </div>

    <div id="wf-m18" class="wf-screen space-y-2" data-role="mobile">
        <div class="text-center font-bold text-sm border-b-2 border-black pb-1">
            M-18 — Translator Bahasa Jawa (Pelajar Mobile)
        </div>
        <div class="sketch-frame w-[320px] min-h-[560px] mx-auto bg-white flex flex-col justify-between p-4">
            <div>
                <div class="border-b-2 border-black pb-2 mb-3 flex justify-between items-center text-xs font-bold">
                    <span class="sketch-box px-2 py-0.5">[=] Menu Pelajar</span>
                    <span>Translator Jawa</span>
                    <span class="sketch-box px-2 py-0.5">Profil</span>
                </div>
                <div class="space-y-3 text-xs">
                    <div class="sketch-box p-2 flex justify-between items-center">
                        <span class="font-bold">Indonesia</span>
                        <span class="sketch-box px-2 py-0.5 text-[10px] font-bold">&lt;-&gt; Tukar</span>
                        <span class="font-bold">Bahasa Jawa</span>
                    </div>
                    <div class="grid grid-cols-2 gap-1.5 text-center text-[11px]">
                        <div class="sketch-box py-1.5 font-bold">[Aktif] Jawa Ngoko</div>
                        <div class="sketch-box py-1.5">Jawa Krama Halus</div>
                    </div>
                    <div class="sketch-box p-3 space-y-2">
                        <div class="font-bold border-b border-black pb-1">Input Teks Sumber</div>
                        <div class="py-5 text-center">Area Ketik Kalimat Bahasa Indonesia / Jawa</div>
                        <div class="flex justify-between items-center border-t border-black pt-2 text-[11px]">
                            <div class="flex gap-1">
                                <span class="sketch-box px-2 py-1">Suara</span>
                                <span class="sketch-box px-2 py-1">Hapus</span>
                            </div>
                            <span class="sketch-box px-3 py-1 font-bold">Terjemahkan</span>
                        </div>
                    </div>
                    <div class="sketch-box p-3 space-y-2">
                        <div class="font-bold border-b border-black pb-1">Hasil Terjemahan (Ngoko / Krama)</div>
                        <div class="py-5 text-center">Area Output Hasil Terjemahan</div>
                        <div class="flex justify-between items-center border-t border-black pt-2 text-[11px]">
                            <span>Ragam: Ngoko</span>
                            <div class="flex gap-1">
                                <span class="sketch-box px-2 py-1">Suara</span>
                                <span class="sketch-box px-2 py-1 font-bold">Salin</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            <div class="border-t-2 border-black pt-2 mt-4 text-center text-xs">
                Footer Mobile Pelajar
            </div>
        </div>
    </div>

    <div id="wf-m19" class="wf-screen space-y-2" data-role="mobile">
        <div class="text-center font-bold text-sm border-b-2 border-black pb-1">
            M-19 — Translator Bahasa Jawa (Pengajar Mobile)
        </div>
        <div class="sketch-frame w-[320px] min-h-[560px] mx-auto bg-white flex flex-col justify-between p-4">
            <div>
                <div class="border-b-2 border-black pb-2 mb-3 flex justify-between items-center text-xs font-bold">
                    <span class="sketch-box px-2 py-0.5">[=] Menu Pengajar</span>
                    <span>Translator Jawa</span>
                    <span class="sketch-box px-2 py-0.5">Profil</span>
                </div>
                <div class="space-y-3 text-xs">
                    <div class="sketch-box p-2 flex justify-between items-center">
                        <span class="font-bold">Indonesia</span>
                        <span class="sketch-box px-2 py-0.5 text-[10px] font-bold">&lt;-&gt; Tukar</span>
                        <span class="font-bold">Bahasa Jawa</span>
                    </div>
                    <div class="grid grid-cols-2 gap-1.5 text-center text-[11px]">
                        <div class="sketch-box py-1.5 font-bold">[Aktif] Jawa Ngoko</div>
                        <div class="sketch-box py-1.5">Jawa Krama Halus</div>
                    </div>
                    <div class="sketch-box p-3 space-y-2">
                        <div class="font-bold border-b border-black pb-1">Input Teks Sumber (Pengajar)</div>
                        <div class="py-5 text-center">Area Ketik Kalimat Bahasa Indonesia / Jawa</div>
                        <div class="flex justify-between items-center border-t border-black pt-2 text-[11px]">
                            <div class="flex gap-1">
                                <span class="sketch-box px-2 py-1">Suara</span>
                                <span class="sketch-box px-2 py-1">Hapus</span>
                            </div>
                            <span class="sketch-box px-3 py-1 font-bold">Terjemahkan</span>
                        </div>
                    </div>
                    <div class="sketch-box p-3 space-y-2">
                        <div class="font-bold border-b border-black pb-1">Hasil Terjemahan (Ngoko / Krama)</div>
                        <div class="py-5 text-center">Area Output Hasil Terjemahan</div>
                        <div class="flex justify-between items-center border-t border-black pt-2 text-[11px]">
                            <span>Ragam: Ngoko</span>
                            <div class="flex gap-1">
                                <span class="sketch-box px-2 py-1">Suara</span>
                                <span class="sketch-box px-2 py-1 font-bold">Salin</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            <div class="border-t-2 border-black pt-2 mt-4 text-center text-xs">
                Footer Mobile Pengajar
            </div>
        </div>
    </div>

    <div id="wf-m20" class="wf-screen space-y-2" data-role="mobile">
        <div class="text-center font-bold text-sm border-b-2 border-black pb-1">
            M-20 — Translator Bahasa Jawa (Admin Mobile)
        </div>
        <div class="sketch-frame w-[320px] min-h-[560px] mx-auto bg-white flex flex-col justify-between p-4">
            <div>
                <div class="border-b-2 border-black pb-2 mb-3 flex justify-between items-center text-xs font-bold">
                    <span class="sketch-box px-2 py-0.5">[=] Menu Admin</span>
                    <span>Translator Jawa</span>
                    <span class="sketch-box px-2 py-0.5">Profil</span>
                </div>
                <div class="space-y-3 text-xs">
                    <div class="sketch-box p-2 flex justify-between items-center">
                        <span class="font-bold">Indonesia</span>
                        <span class="sketch-box px-2 py-0.5 text-[10px] font-bold">&lt;-&gt; Tukar</span>
                        <span class="font-bold">Bahasa Jawa</span>
                    </div>
                    <div class="grid grid-cols-2 gap-1.5 text-center text-[11px]">
                        <div class="sketch-box py-1.5 font-bold">[Aktif] Jawa Ngoko</div>
                        <div class="sketch-box py-1.5">Jawa Krama Halus</div>
                    </div>
                    <div class="sketch-box p-3 space-y-2">
                        <div class="font-bold border-b border-black pb-1">Input Teks Sumber (Admin)</div>
                        <div class="py-5 text-center">Area Ketik Kalimat Bahasa Indonesia / Jawa</div>
                        <div class="flex justify-between items-center border-t border-black pt-2 text-[11px]">
                            <div class="flex gap-1">
                                <span class="sketch-box px-2 py-1">Suara</span>
                                <span class="sketch-box px-2 py-1">Hapus</span>
                            </div>
                            <span class="sketch-box px-3 py-1 font-bold">Terjemahkan</span>
                        </div>
                    </div>
                    <div class="sketch-box p-3 space-y-2">
                        <div class="font-bold border-b border-black pb-1">Hasil Terjemahan (Ngoko / Krama)</div>
                        <div class="py-5 text-center">Area Output Hasil Terjemahan</div>
                        <div class="flex justify-between items-center border-t border-black pt-2 text-[11px]">
                            <span>Ragam: Ngoko</span>
                            <div class="flex gap-1">
                                <span class="sketch-box px-2 py-1">Suara</span>
                                <span class="sketch-box px-2 py-1 font-bold">Salin</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            <div class="border-t-2 border-black pt-2 mt-4 text-center text-xs">
                Footer Mobile Admin
            </div>
        </div>
    </div>
    """

    total_teacher = len(teacher_screens)
    total_admin = len(admin_screens)
    total_mobile = 4
    total_all = total_teacher + total_admin + total_mobile

    html = f"""<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Lo-Fi Wireframe Material Support BasaKula — Pengajar, Admin, &amp; Versi Mobile</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        body {{
            font-family: Arial, Helvetica, sans-serif;
            background-color: #ffffff;
            color: #000000;
        }}
        .sketch-frame {{
            border: 2px solid #000000;
            background-color: #ffffff;
            position: relative;
        }}
        .sketch-box {{
            border: 1.5px solid #000000;
            background-color: #ffffff;
            position: relative;
        }}
        .role-section-header {{
            border: 2.5px solid #000000;
            background-color: #ffffff;
        }}
        @media print {{
            .no-print {{ display: none !important; }}
            .wf-screen {{ page-break-after: always; margin-bottom: 2rem; }}
        }}
    </style>
</head>
<body class="p-6 max-w-[1200px] mx-auto space-y-10">

    <!-- Header & Filter Navigasi Peran: Pengajar, Admin, & Mobile -->
    <header class="no-print sketch-box p-4 flex flex-wrap justify-between items-center gap-3">
        <div>
            <h1 class="font-bold text-lg">Lo-Fi Wireframe Material Support — Pengajar, Admin, &amp; Versi Mobile</h1>
            <p class="text-xs">Mencakup modul Aksara Jawa, Tembang Macapat, Pewayangan, Kawruh Basa, Kamus Kosakata, Kalender, Translator Jawa, Bank Soal, &amp; Mobile Bookmark + Translator ({total_all} Layar)</p>
        </div>
        <div class="flex flex-wrap gap-2 text-xs">
            <button onclick="filterRole('all')" id="btn-all" class="sketch-box px-3 py-1.5 font-bold">[Semua ({total_all})]</button>
            <button onclick="filterRole('teacher')" id="btn-teacher" class="sketch-box px-3 py-1.5">1. Material Support Pengajar ({total_teacher})</button>
            <button onclick="filterRole('admin')" id="btn-admin" class="sketch-box px-3 py-1.5">2. Material Support Admin ({total_admin})</button>
            <button onclick="filterRole('mobile')" id="btn-mobile" class="sketch-box px-3 py-1.5">3. Bookmark &amp; Translator Mobile ({total_mobile})</button>
            <button onclick="window.print()" class="sketch-box px-3 py-1.5 font-bold">Cetak PDF</button>
        </div>
    </header>

    <!-- =================================================================== -->
    <!-- BAGIAN 1: MATERIAL SUPPORT SISI PENGAJAR (GURU)                     -->
    <!-- =================================================================== -->
    <div id="section-teacher" class="space-y-8">
        <div class="role-section-header p-4 text-center space-y-1">
            <h2 class="font-bold text-xl uppercase">BAGIAN 1: DESAIN UI MATERIAL SUPPORT — SISI PENGAJAR (GURU)</h2>
            <p class="text-xs">Halaman kelola materi pendukung pembelajaran Bahasa Jawa untuk peran Pengajar (MS-G01 s/d MS-G{total_teacher:02d})</p>
        </div>
        <div class="space-y-12">
            {"".join(teacher_screens)}
        </div>
    </div>

    <!-- =================================================================== -->
    <!-- BAGIAN 2: MATERIAL SUPPORT SISI ADMIN (ADMINISTRATOR)               -->
    <!-- =================================================================== -->
    <div id="section-admin" class="space-y-8">
        <div class="role-section-header p-4 text-center space-y-1">
            <h2 class="font-bold text-xl uppercase">BAGIAN 2: DESAIN UI MATERIAL SUPPORT — SISI ADMIN (ADMINISTRATOR)</h2>
            <p class="text-xs">Halaman kelola materi pendukung pembelajaran Bahasa Jawa untuk peran Admin (MS-A01 s/d MS-A{total_admin:02d})</p>
        </div>
        <div class="space-y-12">
            {"".join(admin_screens)}
        </div>
    </div>

    <!-- =================================================================== -->
    <!-- BAGIAN 3: BOOKMARK MATERI & TRANSLATOR JAWA (VERSI MOBILE)          -->
    <!-- =================================================================== -->
    <div id="section-mobile" class="space-y-8">
        <div class="role-section-header p-4 text-center space-y-1">
            <h2 class="font-bold text-xl uppercase">BAGIAN 3: DESAIN UI VERSI MOBILE — BOOKMARK MATERI &amp; TRANSLATOR JAWA</h2>
            <p class="text-xs">Tampilan mobile halaman Bookmark Materi Pelajar (M-17) serta Translator Bahasa Jawa Mobile untuk Pelajar (M-18), Pengajar (M-19), &amp; Admin (M-20)</p>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-8 justify-items-center">
            {mobile_bookmark_html}
        </div>
    </div>

    <script>
        function filterRole(role) {{
            const sections = {{
                teacher: document.getElementById('section-teacher'),
                admin: document.getElementById('section-admin'),
                mobile: document.getElementById('section-mobile')
            }};
            if (role === 'all') {{
                Object.values(sections).forEach(el => el.style.display = '');
            }} else {{
                Object.entries(sections).forEach(([k, el]) => {{
                    el.style.display = (k === role) ? '' : 'none';
                }});
            }}
        }}
    </script>
</body>
</html>
"""

    with open("figma_lofi_material_support.html", "w", encoding="utf-8") as f:
        f.write(html)
    with open("docs/figma_lofi_material_support.html", "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Generated figma_lofi_material_support.html successfully ({total_all} screens).")


if __name__ == "__main__":
    generate_material_support_file()
