# -*- coding: utf-8 -*-
"""
Generator Lo-Fi Wireframe Sederhana BasaKula LMS
Dipisahkan secara tegas menjadi 3 bagian sesuai peran:
1. Desain UI Pelajar (Desktop & Mobile)
2. Desain UI Pengajar
3. Desain UI Admin (Kelola Pengajar & Kelola Pelajar dipisah, bukan digabung jadi Kelola Pengguna)
"""

def sidebar_sketch(active_label="Dashboard", role="Pelajar"):
    if role == "Pelajar":
        menus = [
            "Dashboard & Kelas Saya",
            "Kalender Pembelajaran",
            "Aksara Jawa",
            "Tembang Macapat",
            "Pewayangan",
            "Kawruh Basa",
            "Kamus Kosakata",
            "Translator Jawa",
            "Bookmark Saya",
        ]
    elif role == "Pengajar":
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

def topbar_sketch(title="Judul Halaman", role="Pelajar"):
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

def build_desktop_screen(screen_id, code, title, role, body_html, with_sidebar=True, active_menu="Dashboard"):
    role_map = {
        "Pelajar": "student",
        "Pengajar": "teacher",
        "Admin": "admin",
    }
    role_attr = role_map.get(role, "student")

    if with_sidebar:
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
    else:
        inner = f"""
        <div class="sketch-frame min-h-[540px] bg-white flex flex-col items-center justify-center p-10">
            {body_html}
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

def build_mobile_screen(m_num, title, body_html):
    return f"""
    <div id="wf-m{m_num:02d}" class="wf-screen space-y-2" data-role="mobile">
        <div class="text-center font-bold text-sm border-b-2 border-black pb-1">
            M-{m_num:02d} — {title} (Pelajar Mobile)
        </div>
        <div class="sketch-frame w-[320px] min-h-[560px] mx-auto bg-white flex flex-col justify-between p-4">
            <div>
                <div class="border-b-2 border-black pb-2 mb-3 flex justify-between items-center text-xs font-bold">
                    <span class="sketch-box px-2 py-0.5">[=] Menu Pelajar</span>
                    <span>{title}</span>
                    <span class="sketch-box px-2 py-0.5">Profil</span>
                </div>
                <div class="space-y-3 text-sm">
                    {body_html}
                </div>
            </div>
            <div class="border-t-2 border-black pt-2 mt-4 text-center text-xs">
                Footer Mobile Pelajar
            </div>
        </div>
    </div>
    """

def generate_all():
    student_screens = []
    teacher_screens = []
    admin_screens = []

    # =========================================================================
    # BAGIAN 1: DESAIN UI PELAJAR (SISWA)
    # =========================================================================

    # P-01. Login Pelajar
    student_screens.append(build_desktop_screen(
        "wf-p01", "P-01", "Halaman Login", "Pelajar",
        """
        <div class="sketch-box p-8 w-full max-w-md space-y-4 text-center">
            <div class="sketch-box w-20 h-20 mx-auto flex items-center justify-center font-bold">Logo</div>
            <div class="font-bold text-lg">Form Login BasaKula</div>
            <div class="sketch-box p-3 text-left">Input Email</div>
            <div class="sketch-box p-3 text-left">Input Password</div>
            <div class="sketch-box p-3 font-bold">Tombol Masuk</div>
            <div class="sketch-box p-2 text-xs">Link Daftar Akun Pelajar Baru</div>
        </div>
        """,
        with_sidebar=False
    ))

    # P-02. Register Pelajar
    student_screens.append(build_desktop_screen(
        "wf-p02", "P-02", "Halaman Registrasi Pelajar", "Pelajar",
        """
        <div class="sketch-box p-8 w-full max-w-md space-y-4 text-center">
            <div class="font-bold text-lg">Form Pendaftaran Akun Pelajar</div>
            <div class="sketch-box p-3 text-left">Input Nama Lengkap Pelajar</div>
            <div class="sketch-box p-3 text-left">Input Email Pelajar</div>
            <div class="sketch-box p-3 text-left">Dropdown Pilih Jenjang Kelas (SD / SMP / SMA / Umum)</div>
            <div class="sketch-box p-3 text-left">Input Password & Konfirmasi Password</div>
            <div class="sketch-box p-3 font-bold">Tombol Daftar Pelajar</div>
        </div>
        """,
        with_sidebar=False
    ))

    # P-03. Dashboard & Kelas Saya (Pelajar)
    student_screens.append(build_desktop_screen(
        "wf-p03", "P-03", "Dashboard & Kelas Saya (Pelajar)", "Pelajar",
        """
        <div class="sketch-box p-5 flex justify-between items-center">
            <div class="font-bold text-base">Banner Sambutan Pelajar</div>
            <div class="sketch-box px-4 py-2 font-bold">Input Kode Kelas & Tombol Gabung Kelas</div>
        </div>
        <div class="grid grid-cols-2 gap-4">
            <div class="sketch-box p-4 text-center font-bold">Jumlah Kelas Diikuti</div>
            <div class="sketch-box p-4 text-center font-bold">Jumlah Tugas Perlu Dikerjakan</div>
        </div>
        <div class="sketch-box p-5 space-y-3 flex-1">
            <div class="font-bold border-b border-black pb-2">Daftar Ruang Kelas Pelajar</div>
            <div class="grid grid-cols-2 gap-4">
                <div class="sketch-box p-4 space-y-2">
                    <div class="font-bold">Kartu Kelas 1 (Nama Kelas & Nama Pengajar)</div>
                    <div class="sketch-box p-2 text-center text-xs font-bold">Tombol Masuk Kelas</div>
                </div>
                <div class="sketch-box p-4 space-y-2">
                    <div class="font-bold">Kartu Kelas 2 (Nama Kelas & Nama Pengajar)</div>
                    <div class="sketch-box p-2 text-center text-xs font-bold">Tombol Masuk Kelas</div>
                </div>
            </div>
        </div>
        """,
        active_menu="Dashboard & Kelas Saya"
    ))

    # P-04. Ruang Kelas Pelajar (Daftar Minggu, Materi, Tugas, Kuis)
    student_screens.append(build_desktop_screen(
        "wf-p04", "P-04", "Detail Ruang Kelas Pelajar (Daftar Minggu)", "Pelajar",
        """
        <div class="sketch-box p-5 flex justify-between items-center">
            <div class="font-bold">Header Informasi Kelas & Nama Pengajar</div>
            <div class="sketch-box px-3 py-1 text-xs">Kode Kelas</div>
        </div>
        <div class="space-y-4 flex-1">
            <div class="sketch-box p-4 space-y-3">
                <div class="font-bold border-b border-black pb-2">Minggu 1</div>
                <div class="sketch-box p-3 flex justify-between"><span>Postingan Materi Pembelajaran</span><span>[Tombol Baca Materi]</span></div>
                <div class="sketch-box p-3 flex justify-between"><span>Postingan Tugas Kelas</span><span>[Tombol Kumpulkan Tugas]</span></div>
                <div class="sketch-box p-3 flex justify-between"><span>Postingan Evaluasi / Kuis</span><span>[Tombol Kerjakan Kuis]</span></div>
            </div>
            <div class="sketch-box p-4">
                <div class="font-bold">Minggu 2</div>
            </div>
        </div>
        """,
        active_menu="Dashboard & Kelas Saya"
    ))

    # P-05. Detail Materi & Komentar Kelas (Pelajar)
    student_screens.append(build_desktop_screen(
        "wf-p05", "P-05", "Halaman Baca Materi & Diskusi Kelas (Pelajar)", "Pelajar",
        """
        <div class="sketch-box px-4 py-1.5 w-44 text-center text-xs">&lt; Kembali ke Kelas</div>
        <div class="sketch-box p-5 space-y-3">
            <div class="font-bold text-base border-b border-black pb-2">Judul Materi Pembelajaran</div>
            <div class="sketch-box p-6 text-center">Isi Teks Penjelasan Materi</div>
            <div class="sketch-box p-4 flex justify-between items-center">
                <span>Lampiran Berkas Materi (PDF / Dokumen)</span>
                <span class="sketch-box px-3 py-1 text-xs font-bold">Tombol Lihat / Unduh</span>
            </div>
        </div>
        <div class="sketch-box p-4 space-y-2 flex-1">
            <div class="font-bold">Kolom Diskusi / Komentar Kelas</div>
            <div class="sketch-box p-2 text-xs">Daftar Komentar Pelajar & Pengajar</div>
            <div class="flex gap-2">
                <div class="sketch-box p-2 flex-1 text-xs">Input Tulis Komentar</div>
                <div class="sketch-box px-4 py-2 text-xs font-bold">Kirim</div>
            </div>
        </div>
        """,
        active_menu="Dashboard & Kelas Saya"
    ))

    # P-06. Pengumpulan Tugas Kelas (Pelajar)
    student_screens.append(build_desktop_screen(
        "wf-p06", "P-06", "Halaman Pengumpulan Tugas (Pelajar)", "Pelajar",
        """
        <div class="sketch-box px-4 py-1.5 w-44 text-center text-xs">&lt; Kembali ke Kelas</div>
        <div class="sketch-box p-5 space-y-2">
            <div class="font-bold">Judul Tugas, Instruksi, Batas Waktu, & Nilai Maksimal</div>
        </div>
        <div class="sketch-box p-6 space-y-4 flex-1">
            <div class="font-bold border-b border-black pb-2">Form Upload File Tugas Pelajar</div>
            <div class="sketch-box p-8 text-center">Area Pilih / Drag & Drop File Tugas (PDF, DOCX, JPG, PNG)</div>
            <div class="sketch-box p-3">Textarea Catatan Pelajar (Opsional)</div>
            <div class="sketch-box p-3 text-center font-bold">Tombol Kumpulkan Tugas</div>
        </div>
        """,
        active_menu="Dashboard & Kelas Saya"
    ))

    # P-07. Pengerjaan Kuis Kelas (Pelajar)
    student_screens.append(build_desktop_screen(
        "wf-p07", "P-07", "Halaman Pengerjaan Kuis (Pelajar)", "Pelajar",
        """
        <div class="grid grid-cols-3 gap-5 flex-1">
            <div class="col-span-2 sketch-box p-5 flex flex-col justify-between space-y-4">
                <div class="space-y-3">
                    <div class="font-bold border-b border-black pb-2">Soal Nomor 1 dari N</div>
                    <div class="sketch-box p-6">Teks Pertanyaan Soal Kuis</div>
                    <div class="space-y-2">
                        <div class="sketch-box p-3">Pilihan Jawaban A</div>
                        <div class="sketch-box p-3 font-bold">Pilihan Jawaban B [Dipilih]</div>
                        <div class="sketch-box p-3">Pilihan Jawaban C</div>
                        <div class="sketch-box p-3">Pilihan Jawaban D</div>
                    </div>
                </div>
                <div class="flex justify-between border-t border-black pt-3">
                    <div class="sketch-box px-4 py-2">&lt; Sebelumnya</div>
                    <div class="sketch-box px-4 py-2 font-bold">Selesai & Kumpulkan</div>
                </div>
            </div>
            <div class="space-y-4">
                <div class="sketch-box p-4 text-center font-bold">Timer Sisa Waktu Pengerjaan</div>
                <div class="sketch-box p-4 space-y-3">
                    <div class="font-bold text-center border-b border-black pb-1.5">Navigasi Nomor Soal</div>
                    <div class="grid grid-cols-4 gap-2 text-center text-xs">
                        <div class="sketch-box p-2 font-bold">1</div>
                        <div class="sketch-box p-2">2</div>
                        <div class="sketch-box p-2">3</div>
                        <div class="sketch-box p-2">4</div>
                        <div class="sketch-box p-2">5</div>
                        <div class="sketch-box p-2">6</div>
                        <div class="sketch-box p-2">7</div>
                        <div class="sketch-box p-2">8</div>
                    </div>
                </div>
            </div>
        </div>
        """,
        active_menu="Dashboard & Kelas Saya"
    ))

    # P-08. Hasil & Pembahasan Kuis (Pelajar)
    student_screens.append(build_desktop_screen(
        "wf-p08", "P-08", "Halaman Hasil & Pembahasan Kuis (Pelajar)", "Pelajar",
        """
        <div class="sketch-box p-6 text-center space-y-2">
            <div class="font-bold text-xl">Nilai Akhir Pelajar: 80 / 100</div>
            <div class="text-xs">Waktu Pengerjaan & Status Selesai</div>
        </div>
        <div class="sketch-box p-5 space-y-3 flex-1">
            <div class="font-bold border-b border-black pb-2">Rincian Jawaban & Pembahasan Soal</div>
            <div class="sketch-box p-3 space-y-1">
                <div class="font-bold">Soal 1 — Jawaban Pelajar vs Kunci Jawaban</div>
                <div class="sketch-box p-2 text-xs">Penjelasan Pembahasan Soal</div>
            </div>
            <div class="sketch-box p-3 space-y-1">
                <div class="font-bold">Soal 2 — Jawaban Pelajar vs Kunci Jawaban</div>
                <div class="sketch-box p-2 text-xs">Penjelasan Pembahasan Soal</div>
            </div>
        </div>
        """,
        active_menu="Dashboard & Kelas Saya"
    ))

    # P-09. Kalender Pembelajaran (Pelajar)
    student_screens.append(build_desktop_screen(
        "wf-p09", "P-09", "Kalender Pembelajaran (Pelajar)", "Pelajar",
        """
        <div class="flex justify-between items-center">
            <div class="sketch-box px-4 py-2 font-bold">&lt; Navigasi Bulan & Tahun &gt;</div>
            <div class="flex gap-2">
                <div class="sketch-box px-3 py-2 text-xs font-bold">+ Tambah Jadwal Pribadi</div>
                <div class="sketch-box px-3 py-2 text-xs">Ekspor PDF</div>
            </div>
        </div>
        <div class="grid grid-cols-7 gap-2 flex-1">
            <div class="sketch-box p-2 text-center font-bold">Sen</div>
            <div class="sketch-box p-2 text-center font-bold">Sel</div>
            <div class="sketch-box p-2 text-center font-bold">Rab</div>
            <div class="sketch-box p-2 text-center font-bold">Kam</div>
            <div class="sketch-box p-2 text-center font-bold">Jum</div>
            <div class="sketch-box p-2 text-center font-bold">Sab</div>
            <div class="sketch-box p-2 text-center font-bold">Min</div>
            """ + "".join([f'<div class="sketch-box p-3 text-center text-xs">{i}</div>' for i in range(1, 22)]) + """
        </div>
        """,
        active_menu="Kalender Pembelajaran"
    ))

    # P-10. Modul Aksara Jawa (Pelajar)
    student_screens.append(build_desktop_screen(
        "wf-p10", "P-10", "Modul Aksara Jawa — Mode Belajar Pelajar", "Pelajar",
        """
        <div class="flex gap-3">
            <div class="sketch-box p-2.5 flex-1">Input Cari Aksara Jawa</div>
            <div class="sketch-box px-4 py-2.5 font-bold">Tab Kategori (Nglegena / Pasangan / Sandhangan)</div>
        </div>
        <div class="grid grid-cols-5 gap-3 flex-1">
            """ + "".join([f'<div class="sketch-box p-4 flex flex-col items-center justify-center gap-2 text-center"><div class="sketch-box w-14 h-14 flex items-center justify-center font-bold">Simbol</div><div class="text-xs font-bold">Aksara {i}</div><div class="sketch-box px-2 py-0.5 text-[10px]">Detail & Suara</div></div>' for i in range(1, 11)]) + """
        </div>
        """,
        active_menu="Aksara Jawa"
    ))

    # P-11. Modul Tembang Macapat (Pelajar)
    student_screens.append(build_desktop_screen(
        "wf-p11", "P-11", "Modul Tembang Macapat — Mode Belajar Pelajar", "Pelajar",
        """
        <div class="sketch-box p-2.5">Input Cari Pupuh Tembang Macapat</div>
        <div class="grid grid-cols-3 gap-4 flex-1">
            """ + "".join([f'<div class="sketch-box p-4 flex flex-col justify-between gap-2"><div class="font-bold border-b border-black pb-1">Pupuh Macapat {i}</div><div class="sketch-box p-2 text-xs">Aturan Guru Gatra, Wilangan, Lagu</div><div class="sketch-box p-2 text-center text-xs font-bold">Buka Lirik & Audio Tembang</div></div>' for i in range(1, 7)]) + """
        </div>
        """,
        active_menu="Tembang Macapat"
    ))

    # P-12. Modul Pewayangan (Pelajar)
    student_screens.append(build_desktop_screen(
        "wf-p12", "P-12", "Modul Pewayangan — Mode Belajar Pelajar", "Pelajar",
        """
        <div class="flex gap-3">
            <div class="sketch-box p-2.5 flex-1">Input Cari Tokoh Wayang</div>
            <div class="sketch-box px-4 py-2.5 font-bold">Filter Golongan (Pandawa / Kurawa / Punakawan)</div>
        </div>
        <div class="grid grid-cols-4 gap-4 flex-1">
            """ + "".join([f'<div class="sketch-box p-4 flex flex-col items-center justify-between gap-2 text-center"><div class="sketch-box w-24 h-28 flex items-center justify-center text-xs">Gambar Wayang</div><div class="font-bold text-sm">Tokoh Wayang {i}</div><div class="sketch-box w-full py-1 text-xs">Baca Kisah Tokoh</div></div>' for i in range(1, 5)]) + """
        </div>
        """,
        active_menu="Pewayangan"
    ))

    # P-13. Modul Kawruh Basa (Pelajar)
    student_screens.append(build_desktop_screen(
        "wf-p13", "P-13", "Modul Kawruh Basa — Mode Belajar Pelajar", "Pelajar",
        """
        <div class="flex gap-2">
            <div class="sketch-box px-4 py-2 font-bold">Tab Paribasan</div>
            <div class="sketch-box px-4 py-2">Tab Bebasan</div>
            <div class="sketch-box px-4 py-2">Tab Saloka</div>
            <div class="sketch-box px-4 py-2">Tab Pepindhan</div>
        </div>
        <div class="grid grid-cols-2 gap-4 flex-1">
            <div class="sketch-box p-4 space-y-2"><div class="font-bold">Ungkapan Jawa 1</div><div class="sketch-box p-3 text-xs">Arti & Contoh Kalimat</div></div>
            <div class="sketch-box p-4 space-y-2"><div class="font-bold">Ungkapan Jawa 2</div><div class="sketch-box p-3 text-xs">Arti & Contoh Kalimat</div></div>
            <div class="sketch-box p-4 space-y-2"><div class="font-bold">Ungkapan Jawa 3</div><div class="sketch-box p-3 text-xs">Arti & Contoh Kalimat</div></div>
            <div class="sketch-box p-4 space-y-2"><div class="font-bold">Ungkapan Jawa 4</div><div class="sketch-box p-3 text-xs">Arti & Contoh Kalimat</div></div>
        </div>
        """,
        active_menu="Kawruh Basa"
    ))

    # P-14. Kamus Kosakata (Pelajar)
    student_screens.append(build_desktop_screen(
        "wf-p14", "P-14", "Kamus Kosakata Bahasa Jawa — Mode Belajar Pelajar", "Pelajar",
        """
        <div class="flex gap-3">
            <div class="sketch-box p-2.5 flex-1">Input Cari Kata (Indonesia / Ngoko / Krama)</div>
            <div class="sketch-box px-4 py-2.5 font-bold">Filter Kategori Kosakata</div>
        </div>
        <div class="sketch-box p-4 space-y-2 flex-1">
            <div class="grid grid-cols-4 gap-2 sketch-box p-2.5 font-bold text-center text-xs">
                <div>Bahasa Indonesia</div><div>Jawa Ngoko</div><div>Jawa Krama</div><div>Audio Lafal</div>
            </div>
            """ + "".join([f'<div class="grid grid-cols-4 gap-2 sketch-box p-2.5 text-center text-xs"><div>Kata Indo {i}</div><div>Kata Ngoko {i}</div><div>Kata Krama {i}</div><div>[Putar Suara]</div></div>' for i in range(1, 6)]) + """
        </div>
        """,
        active_menu="Kamus Kosakata"
    ))

    # P-15. Translator Jawa (Pelajar)
    student_screens.append(build_desktop_screen(
        "wf-p15", "P-15", "Translator Bahasa Jawa (Pelajar)", "Pelajar",
        """
        <div class="sketch-box p-3 flex justify-between items-center">
            <div class="font-bold">Bahasa Asal: Indonesia</div>
            <div class="sketch-box px-3 py-1 text-xs font-bold">&lt;-&gt; Tukar Bahasa</div>
            <div class="flex gap-2 text-xs">
                <span class="sketch-box px-3 py-1 font-bold">Ragam Ngoko</span>
                <span class="sketch-box px-3 py-1">Ragam Krama Halus</span>
            </div>
        </div>
        <div class="grid grid-cols-2 gap-5 flex-1">
            <div class="sketch-box p-4 flex flex-col justify-between">
                <div class="font-bold border-b border-black pb-2">Kotak Input Teks</div>
                <div class="py-10 text-center text-xs">Area Ketik Kalimat</div>
                <div class="flex justify-between items-center border-t border-black pt-2">
                    <span class="text-xs">Indikator Kata</span>
                    <span class="sketch-box px-4 py-1.5 font-bold text-xs">Tombol Terjemahkan</span>
                </div>
            </div>
            <div class="sketch-box p-4 flex flex-col justify-between">
                <div class="font-bold border-b border-black pb-2">Kotak Hasil Terjemahan</div>
                <div class="py-10 text-center text-xs">Area Output Terjemahan</div>
                <div class="flex justify-end gap-2 border-t border-black pt-2 text-xs">
                    <span class="sketch-box px-3 py-1">Suara</span>
                    <span class="sketch-box px-3 py-1">Salin</span>
                </div>
            </div>
        </div>
        """,
        active_menu="Translator Jawa"
    ))

    # P-16. Bookmark Materi Tersimpan (Pelajar)
    student_screens.append(build_desktop_screen(
        "wf-p16", "P-16", "Bookmark Materi Tersimpan (Pelajar)", "Pelajar",
        """
        <div class="flex gap-2">
            <div class="sketch-box px-4 py-2 font-bold">Semua Bookmark</div>
            <div class="sketch-box px-4 py-2">Aksara Jawa</div>
            <div class="sketch-box px-4 py-2">Tembang Macapat</div>
            <div class="sketch-box px-4 py-2">Pewayangan</div>
        </div>
        <div class="grid grid-cols-3 gap-4 flex-1">
            <div class="sketch-box p-4 flex flex-col justify-between"><div class="font-bold">Item Bookmark 1</div><div class="sketch-box p-2 text-center text-xs">Buka Materi / Hapus Bookmark</div></div>
            <div class="sketch-box p-4 flex flex-col justify-between"><div class="font-bold">Item Bookmark 2</div><div class="sketch-box p-2 text-center text-xs">Buka Materi / Hapus Bookmark</div></div>
            <div class="sketch-box p-4 flex flex-col justify-between"><div class="font-bold">Item Bookmark 3</div><div class="sketch-box p-2 text-center text-xs">Buka Materi / Hapus Bookmark</div></div>
        </div>
        """,
        active_menu="Bookmark Saya"
    ))

    # P-17. Profil Pelajar
    student_screens.append(build_desktop_screen(
        "wf-p17", "P-17", "Pengaturan Profil Pelajar", "Pelajar",
        """
        <div class="grid grid-cols-3 gap-6 flex-1">
            <div class="sketch-box p-5 flex flex-col items-center justify-center gap-3 text-center">
                <div class="sketch-box w-24 h-24 flex items-center justify-center font-bold">Avatar Pelajar</div>
                <div class="font-bold">Nama & Kode Pelajar</div>
                <div class="sketch-box px-3 py-1 text-xs">Jenjang Kelas Pelajar</div>
            </div>
            <div class="col-span-2 sketch-box p-5 space-y-3">
                <div class="font-bold border-b border-black pb-2">Form Ubah Biodata & Password Pelajar</div>
                <div class="sketch-box p-3">Input Nama Lengkap Pelajar</div>
                <div class="sketch-box p-3">Input Email Pelajar</div>
                <div class="sketch-box p-3">Dropdown Jenjang Kelas (SD / SMP / SMA / Umum)</div>
                <div class="sketch-box p-3">Input Password Baru</div>
                <div class="sketch-box p-2.5 w-48 text-center font-bold">Simpan Profil Pelajar</div>
            </div>
        </div>
        """,
        active_menu="Dashboard & Kelas Saya"
    ))

    # =========================================================================
    # BAGIAN 2: DESAIN UI PENGAJAR (GURU)
    # =========================================================================

    # G-01. Dashboard Kelola Kelas (Pengajar)
    teacher_screens.append(build_desktop_screen(
        "wf-g01", "G-01", "Dashboard Kelola Kelas (Pengajar)", "Pengajar",
        """
        <div class="flex justify-between items-center">
            <div class="font-bold text-base">Daftar Ruang Kelas yang Diampu Pengajar</div>
            <div class="sketch-box px-4 py-2 font-bold">+ Buat Kelas Baru</div>
        </div>
        <div class="grid grid-cols-3 gap-4 flex-1">
            <div class="sketch-box p-5 flex flex-col justify-between">
                <div class="space-y-2">
                    <div class="sketch-box p-3 font-bold text-center">Nama Kelas A</div>
                    <div class="text-xs text-center">Kode Kelas & Jumlah Pelajar</div>
                </div>
                <div class="flex gap-2">
                    <div class="sketch-box p-2 flex-1 text-center text-xs font-bold">Kelola Kelas</div>
                    <div class="sketch-box p-2 text-center text-xs">Edit / Hapus</div>
                </div>
            </div>
            <div class="sketch-box p-5 flex flex-col justify-between">
                <div class="space-y-2">
                    <div class="sketch-box p-3 font-bold text-center">Nama Kelas B</div>
                    <div class="text-xs text-center">Kode Kelas & Jumlah Pelajar</div>
                </div>
                <div class="flex gap-2">
                    <div class="sketch-box p-2 flex-1 text-center text-xs font-bold">Kelola Kelas</div>
                    <div class="sketch-box p-2 text-center text-xs">Edit / Hapus</div>
                </div>
            </div>
            <div class="sketch-box p-5 flex flex-col justify-between">
                <div class="space-y-2">
                    <div class="sketch-box p-3 font-bold text-center">Nama Kelas C</div>
                    <div class="text-xs text-center">Kode Kelas & Jumlah Pelajar</div>
                </div>
                <div class="flex gap-2">
                    <div class="sketch-box p-2 flex-1 text-center text-xs font-bold">Kelola Kelas</div>
                    <div class="sketch-box p-2 text-center text-xs">Edit / Hapus</div>
                </div>
            </div>
        </div>
        """,
        active_menu="Kelola Kelas"
    ))

    # G-02. Form Buat Kelas Baru (Pengajar)
    teacher_screens.append(build_desktop_screen(
        "wf-g02", "G-02", "Form Buat Kelas Baru (Pengajar)", "Pengajar",
        """
        <div class="sketch-box p-6 max-w-xl mx-auto w-full space-y-4">
            <div class="font-bold border-b border-black pb-2">Form Buat Ruang Kelas Baru</div>
            <div class="sketch-box p-3">Input Nama Kelas</div>
            <div class="sketch-box p-3">Input Mata Pelajaran / Tingkat Kelas</div>
            <div class="sketch-box p-6">Textarea Deskripsi Kelas</div>
            <div class="flex justify-end gap-3">
                <div class="sketch-box px-4 py-2">Batal</div>
                <div class="sketch-box px-5 py-2 font-bold">Simpan Kelas</div>
            </div>
        </div>
        """,
        active_menu="Buat Kelas Baru"
    ))

    # G-03. Detail Kelas & Manajemen Minggu (Pengajar)
    teacher_screens.append(build_desktop_screen(
        "wf-g03", "G-03", "Detail Kelas & Manajemen Minggu (Pengajar)", "Pengajar",
        """
        <div class="sketch-box p-4 flex justify-between items-center">
            <div class="font-bold">Header Nama Kelas & Kode Kelas</div>
            <div class="flex gap-2 text-xs">
                <span class="sketch-box px-3 py-1.5">Kelola Anggota Pelajar</span>
                <span class="sketch-box px-3 py-1.5 font-bold">+ Tambah Minggu</span>
                <span class="sketch-box px-3 py-1.5 font-bold">+ Buat Postingan Baru</span>
            </div>
        </div>
        <div class="sketch-box p-5 space-y-3 flex-1">
            <div class="flex justify-between items-center border-b border-black pb-2">
                <span class="font-bold">Minggu 1 (Judul Minggu Dapat Diedit)</span>
                <span class="sketch-box px-2 py-1 text-xs">Hapus Minggu</span>
            </div>
            <div class="sketch-box p-3 flex justify-between text-xs"><span>Postingan Materi 1</span><span>[Sembunyikan / Hapus]</span></div>
            <div class="sketch-box p-3 flex justify-between text-xs"><span>Postingan Tugas 1</span><span>[Lihat & Nilai Pengumpulan Pelajar]</span></div>
            <div class="sketch-box p-3 flex justify-between text-xs"><span>Postingan Kuis 1</span><span>[Lihat Rekap Nilai & Ekspor Excel]</span></div>
        </div>
        """,
        active_menu="Kelola Kelas"
    ))

    # G-04. Kelola Anggota Pelajar di Kelas (Pengajar)
    teacher_screens.append(build_desktop_screen(
        "wf-g04", "G-04", "Kelola Daftar Pelajar di Kelas (Pengajar)", "Pengajar",
        """
        <div class="flex justify-between items-center">
            <div class="font-bold">Daftar Pelajar Anggota Kelas</div>
            <div class="sketch-box px-4 py-2 text-xs font-bold">+ Tambah Pelajar ke Kelas (Input Email / Kode Pelajar)</div>
        </div>
        <div class="sketch-box p-4 space-y-2 flex-1">
            <div class="grid grid-cols-4 gap-2 sketch-box p-2.5 font-bold text-center text-xs">
                <div>Nama Pelajar</div><div>Email Pelajar</div><div>Tanggal Bergabung</div><div>Aksi Pengajar</div>
            </div>
            <div class="grid grid-cols-4 gap-2 sketch-box p-2.5 text-center text-xs">
                <div>Pelajar 1</div><div>pelajar1@sch.id</div><div>10 Okt 2026</div><div>[Keluarkan dari Kelas]</div>
            </div>
            <div class="grid grid-cols-4 gap-2 sketch-box p-2.5 text-center text-xs">
                <div>Pelajar 2</div><div>pelajar2@sch.id</div><div>10 Okt 2026</div><div>[Keluarkan dari Kelas]</div>
            </div>
        </div>
        """,
        active_menu="Kelola Kelas"
    ))

    # G-05. Form Buat Postingan Materi / Tugas / Kuis (Pengajar)
    teacher_screens.append(build_desktop_screen(
        "wf-g05", "G-05", "Form Buat Materi / Tugas / Kuis Kelas (Pengajar)", "Pengajar",
        """
        <div class="flex gap-2">
            <div class="sketch-box px-4 py-2 font-bold">Pilih Tipe: Materi</div>
            <div class="sketch-box px-4 py-2">Pilih Tipe: Tugas</div>
            <div class="sketch-box px-4 py-2">Pilih Tipe: Evaluasi / Kuis</div>
        </div>
        <div class="sketch-box p-5 space-y-3 flex-1">
            <div class="grid grid-cols-2 gap-4">
                <div class="sketch-box p-3">Input Judul Postingan</div>
                <div class="sketch-box p-3">Dropdown Pilih Minggu Ke-</div>
            </div>
            <div class="sketch-box p-5">Textarea Deskripsi / Instruksi Pengerjaan</div>
            <div class="sketch-box p-5 text-center">Area Upload File Lampiran / Pengaturan Tenggat & Soal Kuis</div>
            <div class="sketch-box px-6 py-2.5 w-48 text-center font-bold">Publikasikan ke Kelas</div>
        </div>
        """,
        active_menu="Kelola Kelas"
    ))

    # G-06. Penilaian Tugas & Rekap Kuis Pelajar (Pengajar)
    teacher_screens.append(build_desktop_screen(
        "wf-g06", "G-06", "Penilaian Tugas & Rekap Nilai Kuis Pelajar (Pengajar)", "Pengajar",
        """
        <div class="flex justify-between items-center">
            <div class="font-bold">Tabel Pengumpulan Tugas / Nilai Kuis Pelajar</div>
            <div class="flex gap-2 text-xs">
                <span class="sketch-box px-3 py-1.5">Buka / Tutup Akses Pembahasan Kuis</span>
                <span class="sketch-box px-3 py-1.5 font-bold">Ekspor Rekap Nilai (Excel)</span>
            </div>
        </div>
        <div class="sketch-box p-4 space-y-2 flex-1">
            <div class="grid grid-cols-5 gap-2 sketch-box p-2.5 font-bold text-center text-xs">
                <div>Nama Pelajar</div><div>Berkas / Jawaban</div><div>Waktu Kumpul</div><div>Input Nilai & Catatan</div><div>Aksi</div>
            </div>
            <div class="grid grid-cols-5 gap-2 sketch-box p-2.5 text-center text-xs">
                <div>Pelajar 1</div><div>[Unduh Berkas]</div><div>Tepat Waktu</div><div>[Nilai: 90] [Feedback]</div><div>[Simpan Nilai]</div>
            </div>
            <div class="grid grid-cols-5 gap-2 sketch-box p-2.5 text-center text-xs">
                <div>Pelajar 2</div><div>[Unduh Berkas]</div><div>Tepat Waktu</div><div>[Nilai: 85] [Feedback]</div><div>[Simpan Nilai]</div>
            </div>
        </div>
        """,
        active_menu="Kelola Kelas"
    ))

    # G-07. Bank Soal Pengajar
    teacher_screens.append(build_desktop_screen(
        "wf-g07", "G-07", "Bank Soal (Daftar & Form Soal Pengajar)", "Pengajar",
        """
        <div class="flex justify-between items-center">
            <div class="sketch-box p-2 w-72 text-xs">Cari Butir Soal di Bank Soal</div>
            <div class="sketch-box px-4 py-2 font-bold text-xs">+ Tambah Butir Soal Baru</div>
        </div>
        <div class="grid grid-cols-2 gap-4 flex-1">
            <div class="sketch-box p-4 space-y-2">
                <div class="font-bold border-b border-black pb-1">Daftar Soal Tersimpan</div>
                <div class="sketch-box p-3 flex justify-between text-xs"><span>Butir Soal 1 (Pilihan A-D & Kunci)</span><span>[Edit] [Hapus]</span></div>
                <div class="sketch-box p-3 flex justify-between text-xs"><span>Butir Soal 2 (Pilihan A-D & Kunci)</span><span>[Edit] [Hapus]</span></div>
            </div>
            <div class="sketch-box p-4 space-y-2">
                <div class="font-bold border-b border-black pb-1">Form Tambah / Edit Soal</div>
                <div class="sketch-box p-3 text-xs">Textarea Pertanyaan & Upload Gambar Soal</div>
                <div class="sketch-box p-3 text-xs">Input Pilihan Jawaban A, B, C, D + Bobot Skor</div>
                <div class="sketch-box p-3 text-xs">Input Penjelasan Pembahasan Soal</div>
                <div class="sketch-box p-2 text-center text-xs font-bold">Simpan ke Bank Soal</div>
            </div>
        </div>
        """,
        active_menu="Bank Soal"
    ))

    # G-08. Kelola Materi Aksara, Macapat, Wayang, Kawruh & Kosakata (Pengajar)
    teacher_screens.append(build_desktop_screen(
        "wf-g08", "G-08", "Kelola Materi Pembelajaran & Kamus (Pengajar CRUD)", "Pengajar",
        """
        <div class="flex justify-between items-center">
            <div class="font-bold">Tabel Kelola Materi (Aksara Jawa / Macapat / Wayang / Kawruh / Kosakata)</div>
            <div class="sketch-box px-4 py-2 font-bold text-xs">+ Tambah Data Materi Baru</div>
        </div>
        <div class="sketch-box p-4 space-y-2 flex-1">
            <div class="grid grid-cols-4 gap-2 sketch-box p-2.5 font-bold text-center text-xs">
                <div>Judul / Nama Materi</div><div>Kategori</div><div>Ringkasan Isi / Audio / Gambar</div><div>Aksi Pengajar (CRUD)</div>
            </div>
            <div class="grid grid-cols-4 gap-2 sketch-box p-2.5 text-center text-xs">
                <div>Data Materi 1</div><div>Kategori A</div><div>Tersedia</div><div>[Detail] [Edit] [Hapus]</div>
            </div>
            <div class="grid grid-cols-4 gap-2 sketch-box p-2.5 text-center text-xs">
                <div>Data Materi 2</div><div>Kategori B</div><div>Tersedia</div><div>[Detail] [Edit] [Hapus]</div>
            </div>
        </div>
        """,
        active_menu="Aksara Jawa"
    ))

    # G-09. Profil Pengajar
    teacher_screens.append(build_desktop_screen(
        "wf-g09", "G-09", "Pengaturan Profil Pengajar", "Pengajar",
        """
        <div class="grid grid-cols-3 gap-6 flex-1">
            <div class="sketch-box p-5 flex flex-col items-center justify-center gap-3 text-center">
                <div class="sketch-box w-24 h-24 flex items-center justify-center font-bold">Avatar Pengajar</div>
                <div class="font-bold">Nama & Kode Pengajar</div>
                <div class="sketch-box px-3 py-1 text-xs">Status: Pengajar Aktif</div>
            </div>
            <div class="col-span-2 sketch-box p-5 space-y-3">
                <div class="font-bold border-b border-black pb-2">Form Ubah Data Diri & Password Pengajar</div>
                <div class="sketch-box p-3">Input Nama Lengkap Pengajar</div>
                <div class="sketch-box p-3">Input Email Pengajar</div>
                <div class="sketch-box p-3">Input Nomor Telepon Pengajar</div>
                <div class="sketch-box p-3">Input Password Baru</div>
                <div class="sketch-box p-2.5 w-48 text-center font-bold">Simpan Profil Pengajar</div>
            </div>
        </div>
        """,
        active_menu="Kelola Kelas"
    ))

    # =========================================================================
    # BAGIAN 3: DESAIN UI ADMIN (ADMINISTRATOR)
    # =========================================================================

    # A-01. Dashboard Admin
    admin_screens.append(build_desktop_screen(
        "wf-a01", "A-01", "Dashboard Admin", "Admin",
        """
        <div class="grid grid-cols-4 gap-4">
            <div class="sketch-box p-4 text-center font-bold">Total Akun Pelajar</div>
            <div class="sketch-box p-4 text-center font-bold">Total Akun Pengajar</div>
            <div class="sketch-box p-4 text-center font-bold">Total Ruang Kelas</div>
            <div class="sketch-box p-4 text-center font-bold">Total Modul Materi</div>
        </div>
        <div class="grid grid-cols-2 gap-5 flex-1">
            <div class="sketch-box p-4 space-y-2">
                <div class="font-bold border-b border-black pb-1.5">Pintasan Manajemen Akun</div>
                <div class="sketch-box p-3 flex justify-between text-xs"><span>Menu Kelola Data Pengajar</span><span>[Buka Halaman Pengajar]</span></div>
                <div class="sketch-box p-3 flex justify-between text-xs"><span>Menu Kelola Data Pelajar</span><span>[Buka Halaman Pelajar]</span></div>
            </div>
            <div class="sketch-box p-4 space-y-2">
                <div class="font-bold border-b border-black pb-1.5">Log Aktivitas Pelajar & Pengajar Terbaru</div>
                <div class="sketch-box p-2.5 text-xs">Log 1: Pengajar membuat tugas kelas</div>
                <div class="sketch-box p-2.5 text-xs">Log 2: Pelajar mengumpulkan tugas</div>
                <div class="sketch-box p-2.5 text-xs">Log 3: Pelajar mengerjakan kuis</div>
            </div>
        </div>
        """,
        active_menu="Dashboard Admin"
    ))

    # A-02. Kelola Data Pengajar (Admin) — DIPISAH KHUSUS PENGAJAR
    admin_screens.append(build_desktop_screen(
        "wf-a02", "A-02", "Kelola Data Pengajar (Admin)", "Admin",
        """
        <div class="flex justify-between items-center">
            <div class="sketch-box p-2 w-72 text-xs">Cari Nama / Email / Kode Pengajar</div>
            <div class="sketch-box px-4 py-2 font-bold text-xs">+ Tambah Akun Pengajar Baru</div>
        </div>
        <div class="sketch-box p-4 space-y-2 flex-1">
            <div class="grid grid-cols-5 gap-2 sketch-box p-2.5 font-bold text-center text-xs">
                <div>Kode & Nama Pengajar</div><div>Email Pengajar</div><div>No. Telepon</div><div>Status Akun</div><div>Aksi Admin</div>
            </div>
            <div class="grid grid-cols-5 gap-2 sketch-box p-2.5 text-center text-xs">
                <div>Pengajar 1</div><div>guru1@sch.id</div><div>0812xxxx</div><div>Aktif</div><div>[Edit] [Nonaktifkan] [Hapus]</div>
            </div>
            <div class="grid grid-cols-5 gap-2 sketch-box p-2.5 text-center text-xs">
                <div>Pengajar 2</div><div>guru2@sch.id</div><div>0813xxxx</div><div>Nonaktif</div><div>[Edit] [Aktifkan] [Hapus]</div>
            </div>
        </div>
        """,
        active_menu="Kelola Pengajar"
    ))

    # A-03. Form Pendaftaran Akun Pengajar Baru (Admin)
    admin_screens.append(build_desktop_screen(
        "wf-a03", "A-03", "Home / Kelola Pengajar / Form Pendaftaran Akun Pengajar Baru", "Admin",
        """
        <div class="sketch-box p-6 max-w-3xl w-full space-y-5">
            <div class="flex justify-between items-center border-b border-black pb-3">
                <div>
                    <div class="font-bold text-base">Pendaftaran Akun Pengajar Baru</div>
                    <div class="text-xs">Daftarkan akun Pengajar dengan sistem otomatis pembuatan Kode Pengajar</div>
                </div>
                <div class="sketch-box px-4 py-1.5 font-bold text-xs">Role: Pengajar</div>
            </div>
            <div class="grid grid-cols-2 gap-4 text-xs">
                <div class="space-y-1">
                    <div class="font-bold">Nama Lengkap & Gelar Pengajar</div>
                    <div class="sketch-box p-3">Input Nama Lengkap Pengajar</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Alamat Email Pengajar</div>
                    <div class="sketch-box p-3">Input Email Pengajar</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">NIP / Nomor Induk Pengajar</div>
                    <div class="sketch-box p-3">Input NIP Pengajar</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Nomor Telepon Pengajar</div>
                    <div class="sketch-box p-3">Input Nomor Telepon Pengajar</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Kata Sandi Default (Password)</div>
                    <div class="sketch-box p-3">Input Password Default</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Kode Unik Pengajar (Auto-Generated)</div>
                    <div class="sketch-box p-3 font-bold">Kode Otomatis Pengajar (277YYXX)</div>
                </div>
            </div>
            <div class="border-t border-black pt-4 flex justify-end gap-3 text-xs">
                <div class="sketch-box px-4 py-2">Batal</div>
                <div class="sketch-box px-5 py-2 font-bold">Simpan & Daftarkan Pengajar</div>
            </div>
        </div>
        """,
        active_menu="Kelola Pengajar"
    ))

    # A-04. Kelola Data Pelajar (Admin) — DIPISAH KHUSUS PELAJAR
    admin_screens.append(build_desktop_screen(
        "wf-a04", "A-04", "Kelola Data Pelajar (Admin)", "Admin",
        """
        <div class="flex justify-between items-center">
            <div class="sketch-box p-2 w-72 text-xs">Cari Nama / Email / Kode Pelajar</div>
            <div class="sketch-box px-4 py-2 font-bold text-xs">+ Tambah Akun Pelajar Baru</div>
        </div>
        <div class="sketch-box p-4 space-y-2 flex-1">
            <div class="grid grid-cols-5 gap-2 sketch-box p-2.5 font-bold text-center text-xs">
                <div>Kode & Nama Pelajar</div><div>Email Pelajar</div><div>Jenjang Kelas</div><div>Status Akun</div><div>Aksi Admin</div>
            </div>
            <div class="grid grid-cols-5 gap-2 sketch-box p-2.5 text-center text-xs">
                <div>Pelajar 1</div><div>siswa1@sch.id</div><div>SMA Kelas 10</div><div>Aktif</div><div>[Edit] [Nonaktifkan] [Hapus]</div>
            </div>
            <div class="grid grid-cols-5 gap-2 sketch-box p-2.5 text-center text-xs">
                <div>Pelajar 2</div><div>siswa2@sch.id</div><div>SMP Kelas 8</div><div>Aktif</div><div>[Edit] [Nonaktifkan] [Hapus]</div>
            </div>
        </div>
        """,
        active_menu="Kelola Pelajar"
    ))

    # A-05. Form Pendaftaran Akun Pelajar Baru (Admin)
    admin_screens.append(build_desktop_screen(
        "wf-a05", "A-05", "Home / Kelola Pelajar / Form Pendaftaran Akun Pelajar Baru", "Admin",
        """
        <div class="sketch-box p-6 max-w-3xl w-full space-y-5">
            <div class="flex justify-between items-center border-b border-black pb-3">
                <div>
                    <div class="font-bold text-base">Pendaftaran Akun Pelajar Baru</div>
                    <div class="text-xs">Daftarkan akun Pelajar dengan sistem otomatis pembuatan Kode Pelajar</div>
                </div>
                <div class="sketch-box px-4 py-1.5 font-bold text-xs">Role: Pelajar</div>
            </div>
            <div class="grid grid-cols-2 gap-4 text-xs">
                <div class="space-y-1">
                    <div class="font-bold">Nama Lengkap Pelajar</div>
                    <div class="sketch-box p-3">Input Nama Lengkap Pelajar</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Alamat Email Pelajar</div>
                    <div class="sketch-box p-3">Input Email Pelajar</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Jenjang Kelas Pelajar</div>
                    <div class="sketch-box p-3">Dropdown Pilih Jenjang Kelas (SD / SMP / SMA / Umum)</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Nomor Telepon Orang Tua / Wali</div>
                    <div class="sketch-box p-3">Input Nomor Telepon Wali</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Kata Sandi Default (Password)</div>
                    <div class="sketch-box p-3">Input Password Default</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Kode Unik Pelajar (Auto-Generated)</div>
                    <div class="sketch-box p-3 font-bold">Kode Otomatis Pelajar (277MMYYXX)</div>
                </div>
            </div>
            <div class="border-t border-black pt-4 flex justify-end gap-3 text-xs">
                <div class="sketch-box px-4 py-2">Batal</div>
                <div class="sketch-box px-5 py-2 font-bold">Simpan & Daftarkan Pelajar</div>
            </div>
        </div>
        """,
        active_menu="Kelola Pelajar"
    ))

    # A-06. Form Pendaftaran Akun Admin Baru (Admin)
    admin_screens.append(build_desktop_screen(
        "wf-a06", "A-06", "Home / Dashboard Admin / Form Pendaftaran Akun Admin Baru", "Admin",
        """
        <div class="sketch-box p-6 max-w-3xl w-full space-y-5">
            <div class="flex justify-between items-center border-b border-black pb-3">
                <div>
                    <div class="font-bold text-base">Pendaftaran Akun Admin Baru</div>
                    <div class="text-xs">Daftarkan akun Administrator sistem baru</div>
                </div>
                <div class="sketch-box px-4 py-1.5 font-bold text-xs">Role: Admin</div>
            </div>
            <div class="grid grid-cols-2 gap-4 text-xs">
                <div class="space-y-1">
                    <div class="font-bold">Nama Lengkap Admin</div>
                    <div class="sketch-box p-3">Input Nama Lengkap Admin</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Alamat Email Admin</div>
                    <div class="sketch-box p-3">Input Email Admin</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Nomor Telepon Admin</div>
                    <div class="sketch-box p-3">Input Nomor Telepon Admin</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Hak Akses Sistem</div>
                    <div class="sketch-box p-3">Super Administrator</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Kata Sandi Default (Password)</div>
                    <div class="sketch-box p-3">Input Password Default</div>
                </div>
                <div class="space-y-1">
                    <div class="font-bold">Kode Unik Admin (Auto-Generated)</div>
                    <div class="sketch-box p-3 font-bold">Kode Otomatis Admin</div>
                </div>
            </div>
            <div class="border-t border-black pt-4 flex justify-end gap-3 text-xs">
                <div class="sketch-box px-4 py-2">Batal</div>
                <div class="sketch-box px-5 py-2 font-bold">Simpan & Daftarkan Admin</div>
            </div>
        </div>
        """,
        active_menu="Dashboard Admin"
    ))

    # A-07. Log Aktivitas Pelajar & Pengajar (Admin)
    admin_screens.append(build_desktop_screen(
        "wf-a07", "A-07", "Log Aktivitas Pelajar & Pengajar (Admin)", "Admin",
        """
        <div class="flex justify-between items-center gap-3">
            <div class="sketch-box p-2 flex-1 text-xs">Cari Nama Pelajar / Pengajar</div>
            <div class="sketch-box px-4 py-2 text-xs font-bold">Filter Peran: Semua / Pelajar / Pengajar</div>
        </div>
        <div class="sketch-box p-4 space-y-2 flex-1">
            <div class="grid grid-cols-4 gap-2 sketch-box p-2.5 font-bold text-center text-xs">
                <div>Waktu</div><div>Nama & Peran (Pelajar/Pengajar)</div><div>Jenis Aktivitas</div><div>Keterangan</div>
            </div>
            <div class="grid grid-cols-4 gap-2 sketch-box p-2.5 text-center text-xs">
                <div>10:00</div><div>Budi (Pelajar)</div><div>Gabung Kelas</div><div>Masuk ke Kelas Bahasa Jawa</div>
            </div>
            <div class="grid grid-cols-4 gap-2 sketch-box p-2.5 text-center text-xs">
                <div>10:15</div><div>Pak Joko (Pengajar)</div><div>Buat Kuis</div><div>Membuat Kuis Minggu 1</div>
            </div>
        </div>
        """,
        active_menu="Log Aktivitas"
    ))

    # A-08. Kelola Ruang Kelas (Admin)
    admin_screens.append(build_desktop_screen(
        "wf-a08", "A-08", "Kelola Seluruh Ruang Kelas (Admin)", "Admin",
        """
        <div class="flex justify-between items-center gap-3">
            <div class="sketch-box p-2.5 flex-1 text-xs">Cari Nama Ruang Kelas / Nama Pengajar / Kode Kelas</div>
            <div class="sketch-box px-4 py-2.5 text-xs font-bold">+ Buat Ruang Kelas Baru</div>
        </div>
        <div class="grid grid-cols-3 gap-4 flex-1">
            <div class="sketch-box p-5 flex flex-col justify-between space-y-3">
                <div class="space-y-2">
                    <div class="sketch-box p-3 font-bold text-center">Nama Ruang Kelas A</div>
                    <div class="text-xs text-center">Pengajar Pengampu & Kode Kelas</div>
                    <div class="sketch-box p-2 text-center text-xs">Jumlah Pelajar & Jumlah Materi/Tugas/Kuis</div>
                </div>
                <div class="flex gap-2 text-xs">
                    <div class="sketch-box p-2 flex-1 text-center font-bold">Buka Kelas</div>
                    <div class="sketch-box p-2 text-center">Edit</div>
                    <div class="sketch-box p-2 text-center">Hapus</div>
                </div>
            </div>
            <div class="sketch-box p-5 flex flex-col justify-between space-y-3">
                <div class="space-y-2">
                    <div class="sketch-box p-3 font-bold text-center">Nama Ruang Kelas B</div>
                    <div class="text-xs text-center">Pengajar Pengampu & Kode Kelas</div>
                    <div class="sketch-box p-2 text-center text-xs">Jumlah Pelajar & Jumlah Materi/Tugas/Kuis</div>
                </div>
                <div class="flex gap-2 text-xs">
                    <div class="sketch-box p-2 flex-1 text-center font-bold">Buka Kelas</div>
                    <div class="sketch-box p-2 text-center">Edit</div>
                    <div class="sketch-box p-2 text-center">Hapus</div>
                </div>
            </div>
            <div class="sketch-box p-5 flex flex-col justify-between space-y-3">
                <div class="space-y-2">
                    <div class="sketch-box p-3 font-bold text-center">Nama Ruang Kelas C</div>
                    <div class="text-xs text-center">Pengajar Pengampu & Kode Kelas</div>
                    <div class="sketch-box p-2 text-center text-xs">Jumlah Pelajar & Jumlah Materi/Tugas/Kuis</div>
                </div>
                <div class="flex gap-2 text-xs">
                    <div class="sketch-box p-2 flex-1 text-center font-bold">Buka Kelas</div>
                    <div class="sketch-box p-2 text-center">Edit</div>
                    <div class="sketch-box p-2 text-center">Hapus</div>
                </div>
            </div>
        </div>
        """,
        active_menu="Kelola Ruang Kelas"
    ))

    # A-09. Detail Ruang Kelas & Manajemen Minggu (Admin)
    admin_screens.append(build_desktop_screen(
        "wf-a09", "A-09", "Detail Ruang Kelas & Manajemen Minggu (Admin)", "Admin",
        """
        <div class="sketch-box p-4 flex justify-between items-center">
            <div class="font-bold">Header Nama Ruang Kelas, Pengajar Pengampu, & Kode Kelas</div>
            <div class="flex gap-2 text-xs">
                <span class="sketch-box px-3 py-1.5">Kelola Anggota Pelajar</span>
                <span class="sketch-box px-3 py-1.5 font-bold">+ Tambah Minggu</span>
                <span class="sketch-box px-3 py-1.5 font-bold">+ Buat Postingan</span>
            </div>
        </div>
        <div class="sketch-box p-5 space-y-3 flex-1">
            <div class="flex justify-between items-center border-b border-black pb-2">
                <span class="font-bold">Minggu 1</span>
                <span class="sketch-box px-2 py-1 text-xs">Edit / Hapus Minggu</span>
            </div>
            <div class="sketch-box p-3 flex justify-between text-xs"><span>Postingan Materi Pembelajaran</span><span>[Lihat / Hapus]</span></div>
            <div class="sketch-box p-3 flex justify-between text-xs"><span>Postingan Tugas Kelas</span><span>[Lihat Pengumpulan & Nilai]</span></div>
            <div class="sketch-box p-3 flex justify-between text-xs"><span>Postingan Evaluasi / Kuis</span><span>[Lihat Rekap Nilai & Ekspor Excel]</span></div>
        </div>
        """,
        active_menu="Kelola Ruang Kelas"
    ))

    # A-10. Profil Admin
    admin_screens.append(build_desktop_screen(
        "wf-a10", "A-10", "Pengaturan Profil Admin", "Admin",
        """
        <div class="grid grid-cols-3 gap-6 flex-1">
            <div class="sketch-box p-5 flex flex-col items-center justify-center gap-3 text-center">
                <div class="sketch-box w-24 h-24 flex items-center justify-center font-bold">Avatar Admin</div>
                <div class="font-bold">Administrator Sistem</div>
            </div>
            <div class="col-span-2 sketch-box p-5 space-y-3">
                <div class="font-bold border-b border-black pb-2">Form Ubah Data & Password Admin</div>
                <div class="sketch-box p-3">Input Nama Admin</div>
                <div class="sketch-box p-3">Input Email Admin</div>
                <div class="sketch-box p-3">Input Password Baru Admin</div>
                <div class="sketch-box p-2.5 w-48 text-center font-bold">Simpan Profil Admin</div>
            </div>
        </div>
        """,
        active_menu="Dashboard Admin"
    ))

    # =========================================================================
    # 16 LAYAR MOBILE PELAJAR
    # =========================================================================
    mobile_specs = [
        (1, "Login Pelajar", '<div class="sketch-box w-16 h-16 mx-auto flex items-center justify-center font-bold">Logo</div><div class="sketch-box p-3 text-center">Input Email</div><div class="sketch-box p-3 text-center">Input Password</div><div class="sketch-box p-3 text-center font-bold">Tombol Login</div>'),
        (2, "Profil Pelajar", '<div class="sketch-box w-16 h-16 mx-auto flex items-center justify-center font-bold">Foto</div><div class="sketch-box p-3 text-center">Input Nama & Email Pelajar</div><div class="sketch-box p-3 text-center">Dropdown Jenjang Kelas</div><div class="sketch-box p-2 text-center font-bold">Simpan Profil Pelajar</div>'),
        (3, "Dashboard Pelajar", '<div class="sketch-box p-4 text-center font-bold">Banner Sambutan Pelajar</div><div class="sketch-box p-3 text-center">+ Gabung Kelas</div><div class="sketch-box p-4 text-center">Kartu Kelas 1</div><div class="sketch-box p-4 text-center">Kartu Kelas 2</div>'),
        (4, "Kalender Pelajar", '<div class="sketch-box p-2 text-center font-bold">+ Buat Jadwal</div><div class="sketch-box p-6 text-center">Grid Kalender Bulanan</div><div class="sketch-box p-3 text-center">Daftar Agenda</div>'),
        (5, "Katalog Aksara", '<div class="sketch-box p-2 text-center">Cari Aksara</div><div class="grid grid-cols-2 gap-2"><div class="sketch-box p-4 text-center font-bold">Aksara Ha</div><div class="sketch-box p-4 text-center font-bold">Aksara Na</div><div class="sketch-box p-4 text-center font-bold">Aksara Ca</div><div class="sketch-box p-4 text-center font-bold">Aksara Ra</div></div>'),
        (6, "Detail Aksara", '<div class="sketch-box p-8 text-center font-bold">Simbol Aksara Besar</div><div class="sketch-box p-2 text-center font-bold">Tombol Putar Audio</div><div class="sketch-box p-4 text-center">Contoh Kata & Pasangan</div>'),
        (7, "Katalog Macapat", '<div class="sketch-box p-2 text-center">Cari Tembang</div><div class="sketch-box p-4 text-center font-bold">Kartu Tembang 1</div><div class="sketch-box p-4 text-center font-bold">Kartu Tembang 2</div><div class="sketch-box p-4 text-center font-bold">Kartu Tembang 3</div>'),
        (8, "Detail Macapat", '<div class="sketch-box p-3 text-center">Info Guru Gatra & Lagu</div><div class="sketch-box p-6 text-center">Lirik Bait Tembang</div><div class="sketch-box p-3 text-center font-bold">Pemutar Audio Tembang</div>'),
        (9, "Katalog Wayang", '<div class="sketch-box p-2 text-center">Filter Golongan Wayang</div><div class="sketch-box p-4 text-center"><div class="sketch-box h-20 mb-2 flex items-center justify-center">Gambar Wayang</div>Nama Tokoh</div>'),
        (10, "Detail Wayang", '<div class="sketch-box h-28 flex items-center justify-center font-bold">Ilustrasi Wayang</div><div class="sketch-box p-3 text-center font-bold">Nama & Kerajaan</div><div class="sketch-box p-4 text-center">Cerita & Pusaka Tokoh</div>'),
        (11, "Kamus Kosakata", '<div class="sketch-box p-2 text-center">Cari Kosakata</div><div class="sketch-box p-2 text-center font-bold">Filter Kategori</div><div class="sketch-box p-3 text-center">Item Kata 1 (Indo - Ngoko - Krama)</div><div class="sketch-box p-3 text-center">Item Kata 2 (Indo - Ngoko - Krama)</div>'),
        (12, "Translator Jawa", '<div class="sketch-box p-2 text-center font-bold">Pilih Ngoko / Krama</div><div class="sketch-box p-5 text-center">Kotak Input Teks</div><div class="sketch-box p-2 text-center font-bold">Tombol Terjemahkan</div><div class="sketch-box p-5 text-center">Kotak Hasil Terjemahan</div>'),
        (13, "Kawruh Basa", '<div class="sketch-box p-2 text-center font-bold">Tab Kategori Kawruh</div><div class="sketch-box p-4 text-center">Kartu Ungkapan 1</div><div class="sketch-box p-4 text-center">Kartu Ungkapan 2</div>'),
        (14, "Ruang Kelas Pelajar", '<div class="sketch-box p-3 text-center font-bold">Header Kelas</div><div class="sketch-box p-3 text-center font-bold">Minggu 1</div><div class="sketch-box p-3 text-center">Materi & Tugas Minggu 1</div><div class="sketch-box p-3 text-center font-bold">Minggu 2</div>'),
        (15, "Pengerjaan Kuis", '<div class="sketch-box p-2 text-center font-bold">Sisa Waktu (Timer)</div><div class="sketch-box p-5 text-center">Pertanyaan Soal</div><div class="sketch-box p-2 text-center">Pilihan A</div><div class="sketch-box p-2 text-center font-bold">Pilihan B</div><div class="sketch-box p-2 text-center">Pilihan C</div>'),
        (16, "Hasil & Pembahasan", '<div class="sketch-box p-4 text-center font-bold">Skor Nilai Akhir Pelajar</div><div class="sketch-box p-4 text-center">Pembahasan Soal 1</div><div class="sketch-box p-4 text-center">Pembahasan Soal 2</div>'),
    ]

    mobile_screens = [build_mobile_screen(num, title, body) for num, title, body in mobile_specs]

    html = f"""<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Lo-Fi Wireframe BasaKula — Pelajar, Pengajar, dan Admin</title>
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

    <!-- Filter Navigasi Berdasarkan Peran: Pelajar, Pengajar, Admin -->
    <header class="no-print sketch-box p-4 flex flex-wrap justify-between items-center gap-3">
        <div>
            <h1 class="font-bold text-lg">Lo-Fi Wireframe BasaKula (Terpisah: Pelajar, Pengajar, Admin)</h1>
            <p class="text-xs">Desain antarmuka dipisahkan secara spesifik untuk peran Pelajar, Pengajar, dan Admin</p>
        </div>
        <div class="flex flex-wrap gap-2 text-xs">
            <button onclick="filterRole('all')" class="sketch-box px-3 py-1.5 font-bold">Tampilkan Semua</button>
            <button onclick="filterRole('student')" class="sketch-box px-3 py-1.5 font-bold">1. UI Pelajar (17 Desktop)</button>
            <button onclick="filterRole('teacher')" class="sketch-box px-3 py-1.5 font-bold">2. UI Pengajar (9 Desktop)</button>
            <button onclick="filterRole('admin')" class="sketch-box px-3 py-1.5 font-bold">3. UI Admin (10 Desktop)</button>
            <button onclick="filterRole('mobile')" class="sketch-box px-3 py-1.5 font-bold">4. Mobile Pelajar (16 Layar)</button>
            <button onclick="window.print()" class="sketch-box px-3 py-1.5 font-bold">Cetak PDF</button>
        </div>
    </header>

    <!-- ================================================================= -->
    <!-- BAGIAN 1: DESAIN UI PELAJAR                                       -->
    <!-- ================================================================= -->
    <div id="section-student" class="role-group space-y-10" data-group="student">
        <div class="role-section-header p-4 text-center">
            <h2 class="font-bold text-xl uppercase">BAGIAN 1: DESAIN UI PELAJAR (SISWA)</h2>
            <p class="text-xs mt-1">Antarmuka khusus untuk peran Pelajar (Dashboard Kelas Saya, Materi, Tugas, Kuis, Modul Belajar, & Profil Pelajar)</p>
        </div>
        <div class="space-y-12">
            {"".join(student_screens)}
        </div>
    </div>

    <!-- ================================================================= -->
    <!-- BAGIAN 2: DESAIN UI PENGAJAR                                      -->
    <!-- ================================================================= -->
    <div id="section-teacher" class="role-group space-y-10 pt-8" data-group="teacher">
        <div class="role-section-header p-4 text-center">
            <h2 class="font-bold text-xl uppercase">BAGIAN 2: DESAIN UI PENGAJAR (GURU)</h2>
            <p class="text-xs mt-1">Antarmuka khusus untuk peran Pengajar (Kelola Kelas, Minggu, Anggota Pelajar, Penilaian Tugas, Rekap Kuis, Bank Soal, CRUD Materi, & Profil Pengajar)</p>
        </div>
        <div class="space-y-12">
            {"".join(teacher_screens)}
        </div>
    </div>

    <!-- ================================================================= -->
    <!-- BAGIAN 3: DESAIN UI ADMIN                                         -->
    <!-- ================================================================= -->
    <div id="section-admin" class="role-group space-y-10 pt-8" data-group="admin">
        <div class="role-section-header p-4 text-center">
            <h2 class="font-bold text-xl uppercase">BAGIAN 3: DESAIN UI ADMIN (ADMINISTRATOR)</h2>
            <p class="text-xs mt-1">Antarmuka khusus untuk peran Admin (Dashboard Admin, Kelola Data Pengajar, Kelola Data Pelajar, Log Aktivitas, & Profil Admin)</p>
        </div>
        <div class="space-y-12">
            {"".join(admin_screens)}
        </div>
    </div>

    <!-- ================================================================= -->
    <!-- BAGIAN 4: DESAIN UI MOBILE PELAJAR                                -->
    <!-- ================================================================= -->
    <div id="section-mobile" class="role-group space-y-8 pt-8" data-group="mobile">
        <div class="role-section-header p-4 text-center">
            <h2 class="font-bold text-xl uppercase">BAGIAN 4: DESAIN UI MOBILE PELAJAR (16 LAYAR)</h2>
            <p class="text-xs mt-1">Antarmuka responsif mobile khusus untuk peran Pelajar</p>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {"".join(mobile_screens)}
        </div>
    </div>

    <script>
        function filterRole(role) {{
            const groups = document.querySelectorAll('.role-group');
            groups.forEach(g => {{
                if (role === 'all' || g.dataset.group === role) {{
                    g.style.display = 'block';
                }} else {{
                    g.style.display = 'none';
                }}
            }});
        }}
    </script>
</body>
</html>
"""

    paths = [
        r"c:\Users\USER\Downloads\TA_IvanLeonardo_160423189\figma_lofi_wireframes.html",
        r"c:\Users\USER\Downloads\TA_IvanLeonardo_160423189\docs\figma_lofi_wireframes.html",
    ]
    for p in paths:
        with open(p, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"Saved: {p} ({len(html)} bytes)")

if __name__ == "__main__":
    generate_all()
