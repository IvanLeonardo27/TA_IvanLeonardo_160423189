/**
 * BasaKula LMS - Interactive Visual Spotlight Tutorial Tour Engine (Driver.js v1.3.x)
 * Menyorot langsung tab sidebar, tombol aksi, dan bagian halaman dengan spotlight cutout,
 * border menyala, serta panah penunjuk interaktif pada Desktop maupun Mobile.
 */

window.BasaKulaTutorial = (function () {
    let driverObj = null;
    let sidebarWasCollapsedDesktop = false;

    function isMobileScreen() {
        return window.innerWidth < 992;
    }

    function locBadge(locText) {
        return `<div class="tour-loc-badge"><i class="fa-solid fa-hand-pointer me-1"></i> Bagian: <b>${locText}</b></div>`;
    }

    function getStepsForRole(role) {
        const r = (role || 'student').toLowerCase();
        const sidePos = isMobileScreen() ? 'bottom' : 'right';

        if (r === 'admin') {
            return [
                {
                    element: '#sidebarCollapse',
                    mobileOnly: true,
                    popover: {
                        title: '📱 Tombol Menu Navigasi',
                        description: `${locBadge('Navbar Kiri Atas (☰)')}Tekan tombol garis tiga ini untuk membuka atau menutup daftar menu Admin di layar HP/tablet.`,
                        side: 'bottom',
                        align: 'start'
                    }
                },
                {
                    element: '[data-tour="sidebar-header"]',
                    popover: {
                        title: '🎓 Panel Administrator BasaKula',
                        description: `${locBadge('Logo & Header Sidebar')}Selamat datang di Panel Admin! Panduan ini akan menyorot langsung setiap tab menu dan tombol penting di layar Anda.`,
                        side: sidePos,
                        align: 'start'
                    }
                },
                {
                    element: '[data-tour="sidebar-dashboard-admin"]',
                    popover: {
                        title: '🛡️ Tab Dashboard Admin',
                        description: `${locBadge('Menu Sidebar • Dashboard Admin')}Klik tab yang disorot ini untuk melihat ringkasan statistik pengajar, pelajar, ruang kelas, dan aktivitas sistem.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-kelola-pengajar"]',
                    popover: {
                        title: '👨‍🏫 Tab Kelola Pengajar',
                        description: `${locBadge('Menu Sidebar • Kelola Pengajar')}Klik tab ini untuk mendaftarkan akun guru baru, mengedit data, mereset kata sandi, atau menonaktifkan akun pengajar.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-kelola-pelajar"]',
                    popover: {
                        title: '🎓 Tab Kelola Pelajar',
                        description: `${locBadge('Menu Sidebar • Kelola Pelajar')}Klik tab ini untuk mengelola akun seluruh siswa, memverifikasi kode pelajar, serta memantau status aktif akun.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-log-aktivitas"]',
                    popover: {
                        title: '🕒 Tab Log Aktivitas',
                        description: `${locBadge('Menu Sidebar • Log Aktivitas')}Klik tab ini untuk memeriksa riwayat login, aktivitas kelas, dan audit trail seluruh pengguna.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-kelola-kelas"]',
                    popover: {
                        title: '🏫 Tab Kelola Ruang Kelas',
                        description: `${locBadge('Menu Sidebar • Kelola Ruang Kelas')}Klik tab ini untuk memantau, membuka, atau mengelola seluruh ruang kelas aktif di BasaKula.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-bank-soal"]',
                    popover: {
                        title: '📦 Tab Bank Soal',
                        description: `${locBadge('Menu Sidebar • Bank Soal')}Klik tab ini untuk membuat dan mengelola koleksi butir soal evaluasi pilihan ganda.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-kalender"]',
                    popover: {
                        title: '📅 Tab Kalender Sistem',
                        description: `${locBadge('Menu Sidebar • Kalender')}Klik tab ini untuk melihat penanggalan sistem, libur nasional, dan ekspor kalender PDF.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-aksara"]',
                    popover: {
                        title: '📜 Tab Aksara Jawa',
                        description: `${locBadge('Menu Sidebar • Material Support')}Klik tab ini untuk mengelola materi 20 Aksara Nglegena, Pasangan, Sandhangan, dan Angka Jawa.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-macapat"]',
                    popover: {
                        title: '🎵 Tab Tembang Macapat',
                        description: `${locBadge('Menu Sidebar • Material Support')}Klik tab ini untuk mengelola materi pupuh Macapat, aturan Guru Gatra/Wilangan/Lagu, dan audionya.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-wayang"]',
                    popover: {
                        title: '🎭 Tab Pewayangan',
                        description: `${locBadge('Menu Sidebar • Material Support')}Klik tab ini untuk mengelola katalog tokoh wayang (Pandawa, Kurawa, Punakawan) beserta kisah dan gambarnya.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-kawruh-basa"]',
                    popover: {
                        title: '📚 Tab Kawruh Basa',
                        description: `${locBadge('Menu Sidebar • Material Support')}Klik tab ini untuk mengelola ungkapan Jawa seperti Paribasan, Bebasan, Saloka, dan Pepindhan.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-kamus"]',
                    popover: {
                        title: '📖 Tab Kamus Kosakata',
                        description: `${locBadge('Menu Sidebar • Kamus Kosakata')}Klik tab ini untuk menambah, mengubah, atau mencari padanan kosakata Indonesia, Ngoko, dan Krama.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-translator"]',
                    popover: {
                        title: '🔤 Tab Translator Jawa',
                        description: `${locBadge('Menu Sidebar • Translator Jawa')}Klik tab ini untuk menerjemahkan teks Indonesia ke Jawa Ngoko atau Krama Halus secara instan.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-user-profile"]',
                    popover: {
                        title: '👤 Menu Profil & Logout',
                        description: `${locBadge('Sidebar Bawah • Akun Admin')}Klik bagian akun ini untuk mengubah profil/kata sandi atau keluar (Logout) dari sistem.`,
                        side: sidePos,
                        align: 'end'
                    }
                },
                {
                    element: '[data-tour="admin-btn-tambah-pengajar"]',
                    popover: {
                        title: '⚡ Tombol Tambah Pengajar',
                        description: `${locBadge('Tombol Aksi di Halaman')}Tekan tombol ini untuk langsung membuka formulir pendaftaran akun Pengajar baru.`,
                        side: 'bottom',
                        align: 'start'
                    }
                },
                {
                    element: '[data-tour="admin-btn-tambah-pelajar"]',
                    popover: {
                        title: '⚡ Tombol Tambah Pelajar',
                        description: `${locBadge('Tombol Aksi di Halaman')}Tekan tombol ini untuk langsung mendaftarkan akun Pelajar baru ke sistem.`,
                        side: 'bottom',
                        align: 'start'
                    }
                },
                {
                    element: '[data-tour="btn-tutorial-trigger"]',
                    popover: {
                        title: '❓ Tombol Tutorial System',
                        description: `${locBadge('Navbar Kanan Atas')}Tekan tombol <b>Tutorial System</b> ini kapan saja untuk memutar ulang panduan interaktif ini!`,
                        side: 'bottom',
                        align: 'end'
                    }
                }
            ];
        } else if (r === 'teacher' || r === 'pengajar') {
            return [
                {
                    element: '#sidebarCollapse',
                    mobileOnly: true,
                    popover: {
                        title: '📱 Tombol Menu Pengajar',
                        description: `${locBadge('Navbar Kiri Atas (☰)')}Tekan tombol garis tiga ini untuk membuka dan menutup menu navigasi Pengajar pada layar HP/tablet.`,
                        side: 'bottom',
                        align: 'start'
                    }
                },
                {
                    element: '[data-tour="sidebar-header"]',
                    popover: {
                        title: '🎓 Ruang Pengajar BasaKula',
                        description: `${locBadge('Logo & Header Sidebar')}Sugeng rawuh! Panduan ini akan menyorot langsung letak setiap tab menu dan tombol utama untuk mengelola kelas Anda.`,
                        side: sidePos,
                        align: 'start'
                    }
                },
                {
                    element: '[data-tour="sidebar-kelola-kelas"]',
                    popover: {
                        title: '🏫 Tab Kelola Kelas',
                        description: `${locBadge('Menu Sidebar • Kelola Kelas')}Klik tab ini untuk membuka kelas yang Anda ampu, mengatur minggu pertemuan, materi, tugas, kuis, dan anggota siswa.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-buat-kelas"]',
                    popover: {
                        title: '➕ Tab Buat Kelas Baru',
                        description: `${locBadge('Menu Sidebar • Buat Kelas Baru')}Klik tab ini untuk membuat ruang kelas baru beserta kode unik yang dapat dibagikan ke pelajar.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-bank-soal"]',
                    popover: {
                        title: '📦 Tab Bank Soal',
                        description: `${locBadge('Menu Sidebar • Bank Soal')}Klik tab ini untuk membuat dan menyimpan kumpulan soal kuis yang bisa dipakai ulang di berbagai kelas.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-kalender"]',
                    popover: {
                        title: '📅 Tab Kalender Pembelajaran',
                        description: `${locBadge('Menu Sidebar • Kalender Pembelajaran')}Klik tab ini untuk memantau tenggat tugas, jadwal kuis, membuat agenda pribadi, serta ekspor PDF.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-aksara"]',
                    popover: {
                        title: '📜 Tab Aksara Jawa',
                        description: `${locBadge('Menu Sidebar • Material Support')}Klik tab ini untuk mengakses dan mengelola materi 20 Aksara Nglegena, Pasangan, dan Sandhangan.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-macapat"]',
                    popover: {
                        title: '🎵 Tab Tembang Macapat',
                        description: `${locBadge('Menu Sidebar • Material Support')}Klik tab ini untuk mengakses dan mengelola materi pupuh Tembang Macapat beserta audionya.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-wayang"]',
                    popover: {
                        title: '🎭 Tab Pewayangan',
                        description: `${locBadge('Menu Sidebar • Material Support')}Klik tab ini untuk mengakses dan mengelola ensiklopedia tokoh pewayangan Jawa.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-kawruh-basa"]',
                    popover: {
                        title: '📚 Tab Kawruh Basa',
                        description: `${locBadge('Menu Sidebar • Material Support')}Klik tab ini untuk mengelola materi Paribasan, Bebasan, Saloka, dan Pepindhan.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-kamus"]',
                    popover: {
                        title: '📖 Tab Kamus Kosakata',
                        description: `${locBadge('Menu Sidebar • Kamus Kosakata')}Klik tab ini untuk mencari atau menambah kosakata Bahasa Jawa Ngoko dan Krama lengkap dengan audio.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-translator"]',
                    popover: {
                        title: '🔤 Tab Translator Jawa',
                        description: `${locBadge('Menu Sidebar • Translator Jawa')}Klik tab ini untuk menerjemahkan teks Indonesia ke Jawa Ngoko dan Krama Halus.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-user-profile"]',
                    popover: {
                        title: '👤 Menu Profil & Logout',
                        description: `${locBadge('Sidebar Bawah • Akun Pengajar')}Klik bagian akun ini untuk memperbarui biodata, mengganti kata sandi, atau keluar (Logout).`,
                        side: sidePos,
                        align: 'end'
                    }
                },
                {
                    element: '[data-tour="teacher-btn-buat-kelas"]',
                    popover: {
                        title: '⚡ Tombol Buat Kelas Baru',
                        description: `${locBadge('Tombol Aksi di Halaman')}Tekan tombol ini untuk langsung membuka formulir pembuatan ruang kelas baru.`,
                        side: 'bottom',
                        align: 'end'
                    }
                },
                {
                    element: '[data-tour="calendar-btn-buat-jadwal"]',
                    popover: {
                        title: '➕ Tombol Buat Jadwal Pribadi',
                        description: `${locBadge('Halaman Kalender')}Tekan tombol ini untuk menambahkan catatan jadwal pribadi ke kalender Anda.`,
                        side: 'bottom',
                        align: 'end'
                    }
                },
                {
                    element: '#translateBtn',
                    popover: {
                        title: '✨ Tombol Terjemahkan',
                        description: `${locBadge('Halaman Translator')}Setelah mengetik kalimat di kotak input, tekan tombol ini untuk melihat hasil terjemahan Ngoko / Krama.`,
                        side: 'top',
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="btn-tutorial-trigger"]',
                    popover: {
                        title: '❓ Tombol Tutorial System',
                        description: `${locBadge('Navbar Kanan Atas')}Klik tombol <b>Tutorial System</b> ini kapan saja jika ingin melihat kembali letak fitur dan tombol di sistem.`,
                        side: 'bottom',
                        align: 'end'
                    }
                }
            ];
        } else {
            // Student / Pelajar
            return [
                {
                    element: '#sidebarCollapse',
                    mobileOnly: true,
                    popover: {
                        title: '📱 Tombol Menu Belajar',
                        description: `${locBadge('Navbar Kiri Atas (☰)')}Tekan tombol garis tiga ini untuk membuka seluruh daftar menu ruang kelas dan modul belajar di HP kamu.`,
                        side: 'bottom',
                        align: 'start'
                    }
                },
                {
                    element: '[data-tour="sidebar-header"]',
                    popover: {
                        title: '🎓 Sugeng Rawuh di BasaKula!',
                        description: `${locBadge('Logo & Header Sidebar')}Selamat datang! Mari ikuti panduan visual ini untuk melihat langsung posisi setiap tab dan tombol belajar Bahasa Jawa.`,
                        side: sidePos,
                        align: 'start'
                    }
                },
                {
                    element: '[data-tour="sidebar-dashboard-siswa"]',
                    popover: {
                        title: '🏠 Tab Dashboard & Kelas Saya',
                        description: `${locBadge('Menu Sidebar • Dashboard & Kelas')}Klik tab ini untuk melihat seluruh kelas yang kamu ikuti, membuka materi minggu, mengumpulkan tugas, dan mengerjakan kuis.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-kalender"]',
                    popover: {
                        title: '📅 Tab Kalender Pembelajaran',
                        description: `${locBadge('Menu Sidebar • Kalender Pembelajaran')}Klik tab ini untuk memantau tenggat tugas, jadwal kuis, dan mencatat jadwal belajar pribadimu.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-aksara"]',
                    popover: {
                        title: '📜 Tab Aksara Jawa',
                        description: `${locBadge('Menu Sidebar • Modul Belajar')}Klik tab ini untuk belajar 20 Aksara Nglegena, Pasangan, dan Sandhangan lengkap dengan suara pelafalan.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-macapat"]',
                    popover: {
                        title: '🎵 Tab Tembang Macapat',
                        description: `${locBadge('Menu Sidebar • Modul Belajar')}Klik tab ini untuk mempelajari pupuh Tembang Macapat, aturan Guru Gatra/Wilangan/Lagu, dan mendengarkan audionya.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-wayang"]',
                    popover: {
                        title: '🎭 Tab Pewayangan',
                        description: `${locBadge('Menu Sidebar • Modul Belajar')}Klik tab ini untuk mengenal tokoh pewayangan Jawa seperti Pandawa, Punakawan, dan Kurawa.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-kawruh-basa"]',
                    popover: {
                        title: '📚 Tab Kawruh Basa',
                        description: `${locBadge('Menu Sidebar • Modul Belajar')}Klik tab ini untuk belajar peribahasa dan ungkapan Jawa (Paribasan, Bebasan, Saloka, Pepindhan).`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-kamus"]',
                    popover: {
                        title: '📖 Tab Kamus Kosakata',
                        description: `${locBadge('Menu Sidebar • Kamus Kosakata')}Klik tab ini untuk mencari arti kosakata Bahasa Indonesia, Ngoko, dan Krama beserta audionya.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-translator"]',
                    popover: {
                        title: '🔤 Tab Translator Jawa',
                        description: `${locBadge('Menu Sidebar • Translator Jawa')}Klik tab ini untuk menerjemahkan kata atau kalimat ke Bahasa Jawa Ngoko dan Krama Halus.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-bookmark"]',
                    popover: {
                        title: '🔖 Tab Bookmark Saya',
                        description: `${locBadge('Menu Sidebar • Bookmark')}Klik tab ini untuk membuka kembali materi favorit yang sudah kamu simpan dengan ikon bookmark.`,
                        side: sidePos,
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="sidebar-user-profile"]',
                    popover: {
                        title: '👤 Menu Profil & Logout',
                        description: `${locBadge('Sidebar Bawah • Akun Pelajar')}Klik bagian akun ini untuk mengedit profil, mengganti kata sandi, atau keluar (Logout) dari akunmu.`,
                        side: sidePos,
                        align: 'end'
                    }
                },
                {
                    element: '[data-tour="student-btn-gabung-kelas"]',
                    popover: {
                        title: '⚡ Tombol Gabung Kelas',
                        description: `${locBadge('Tombol Aksi di Dashboard')}Tekan tombol ini lalu masukkan kode kelas dari gurumu untuk langsung bergabung ke ruang kelas!`,
                        side: 'bottom',
                        align: 'end'
                    }
                },
                {
                    element: '[data-tour="calendar-btn-buat-jadwal"]',
                    popover: {
                        title: '➕ Tombol Buat Jadwal Pribadi',
                        description: `${locBadge('Halaman Kalender')}Tekan tombol ini untuk membuat pengingat jadwal belajar pribadi di kalendermu.`,
                        side: 'bottom',
                        align: 'end'
                    }
                },
                {
                    element: '#translateBtn',
                    popover: {
                        title: '✨ Tombol Terjemahkan',
                        description: `${locBadge('Halaman Translator')}Ketik teks di kolom kiri, pilih ragam Ngoko atau Krama Halus, lalu klik tombol ini untuk menerjemahkan.`,
                        side: 'top',
                        align: 'center'
                    }
                },
                {
                    element: '[data-tour="btn-tutorial-trigger"]',
                    popover: {
                        title: '❓ Tombol Tutorial System',
                        description: `${locBadge('Navbar Kanan Atas')}Jika lupa letak menu atau tombol tertentu, klik tombol <b>Tutorial System</b> ini kapan saja!`,
                        side: 'bottom',
                        align: 'end'
                    }
                }
            ];
        }
    }

    function openSidebarForTour(sidebar, backdrop, isMobile) {
        if (!sidebar) return;
        if (isMobile) {
            // Pada mobile (< 992px), class .active MENAMPILKAN drawer sidebar
            sidebar.classList.add('active');
            sidebar.classList.add('tour-open');
            if (backdrop) backdrop.classList.remove('active');
            document.body.classList.add('sidebar-open');
        } else {
            // Pada desktop (>= 992px), class .active MENYEMBUNYIKAN sidebar -> wajib dihapus agar sidebar selalu terlihat!
            sidebar.classList.remove('active');
            sidebar.classList.add('tour-open');
        }
    }

    function closeMobileSidebarForTour(sidebar, backdrop, isMobile) {
        if (!sidebar || !isMobile) return;
        sidebar.classList.remove('active');
        sidebar.classList.remove('tour-open');
        if (backdrop) backdrop.classList.remove('active');
        document.body.classList.remove('sidebar-open');
    }

    function cleanupSidebar() {
        const sidebar = document.querySelector('.sidebar');
        const backdrop = document.getElementById('sidebar-backdrop');
        const isMobile = isMobileScreen();
        if (sidebar) {
            sidebar.classList.remove('tour-open');
            if (isMobile) {
                sidebar.classList.remove('active');
            } else if (sidebarWasCollapsedDesktop) {
                sidebar.classList.add('active');
            } else {
                sidebar.classList.remove('active');
            }
        }
        if (backdrop) {
            backdrop.classList.remove('active');
        }
        document.body.classList.remove('sidebar-open');
    }

    function initDriver() {
        if (typeof window.driver === 'undefined') {
            console.warn('Driver.js is not loaded yet.');
            return null;
        }

        const driverFn = window.driver.js ? window.driver.js.driver : window.driver;

        return driverFn({
            animate: true,
            overlayColor: '#0f172a',
            overlayOpacity: 0.72,
            stagePadding: 8,
            stageRadius: 14,
            popoverOffset: 14,
            smoothScroll: false,
            allowClose: true,
            overlayClickNext: false,
            popoverClass: 'basakula-tour-popover',
            nextBtnText: 'Selanjutnya ➔',
            prevBtnText: '⇠ Sebelumnya',
            doneBtnText: 'Selesai ✨',
            progressText: 'Langkah {{current}} dari {{total}}',
            showProgress: true,
            onHighlightStarted: function (element) {
                const isMobile = isMobileScreen();
                const sidebar = document.querySelector('.sidebar');
                const backdrop = document.getElementById('sidebar-backdrop');
                const isInsideSidebar = !!(element && sidebar && sidebar.contains(element));

                if (isInsideSidebar) {
                    openSidebarForTour(sidebar, backdrop, isMobile);
                    try {
                        element.scrollIntoView({ behavior: 'instant', block: 'center', inline: 'nearest' });
                    } catch (e) {
                        element.scrollIntoView();
                    }
                } else {
                    closeMobileSidebarForTour(sidebar, backdrop, isMobile);
                    if (element) {
                        try {
                            element.scrollIntoView({ behavior: 'instant', block: 'center', inline: 'nearest' });
                        } catch (e) {
                            element.scrollIntoView();
                        }
                    }
                }

                // Segera sinkronkan posisi kotak spotlight cutout setelah sidebar & scroll siap
                requestAnimationFrame(function () {
                    if (driverObj && typeof driverObj.refresh === 'function') {
                        driverObj.refresh();
                    }
                });
            },
            onHighlighted: function () {
                setTimeout(function () {
                    if (driverObj && typeof driverObj.refresh === 'function') {
                        driverObj.refresh();
                    }
                }, 120);
            },
            onDestroyed: function () {
                cleanupSidebar();
                driverObj = null;
            }
        });
    }

    function startTour() {
        const sidebar = document.querySelector('.sidebar');
        sidebarWasCollapsedDesktop = !!(sidebar && !isMobileScreen() && sidebar.classList.contains('active'));

        // Pastikan sidebar desktop dalam keadaan terbuka sebelum mendeteksi elemen
        if (sidebar && !isMobileScreen()) {
            sidebar.classList.remove('active');
        }

        if (driverObj && typeof driverObj.destroy === 'function') {
            driverObj.destroy();
            driverObj = null;
        }

        driverObj = initDriver();
        if (!driverObj) {
            alert('Panduan tutorial sedang disiapkan. Silakan coba sebentar lagi.');
            return;
        }

        const role = window.BASAKULA_USER_ROLE || 'student';
        const isMobile = isMobileScreen();
        const rawSteps = getStepsForRole(role);

        // Filter langkah agar hanya menyorot elemen yang benar-benar ada di halaman aktif
        const validSteps = rawSteps.filter(step => {
            if (step.mobileOnly && !isMobile) return false;
            if (!step.element) return true;

            const el = document.querySelector(step.element);
            if (!el) return false;

            // Elemen di dalam sidebar selalu valid karena sidebar akan dibuka otomatis saat step tersebut aktif
            if (sidebar && sidebar.contains(el)) {
                return true;
            }

            const style = window.getComputedStyle(el);
            if (style.display === 'none' || style.visibility === 'hidden') return false;
            const rect = el.getBoundingClientRect();
            if (rect.width === 0 && rect.height === 0) return false;
            return true;
        });

        if (validSteps.length === 0) {
            console.log('No valid tour elements found on current page.');
            return;
        }

        driverObj.setSteps(validSteps);
        driverObj.drive();
    }

    // Fallback: pastikan tombol Selesai atau tombol Close (x) selalu mengakhiri tur dengan bersih
    document.addEventListener('click', function (e) {
        const btn = e.target.closest('.driver-popover-next-btn, .driver-popover-close-btn');
        if (!btn || !driverObj) return;

        if (btn.classList.contains('driver-popover-close-btn')) {
            setTimeout(function () {
                if (driverObj && typeof driverObj.destroy === 'function') {
                    driverObj.destroy();
                }
            }, 15);
        } else if (btn.classList.contains('driver-popover-next-btn') && typeof driverObj.hasNextStep === 'function' && !driverObj.hasNextStep()) {
            setTimeout(function () {
                if (driverObj && typeof driverObj.destroy === 'function') {
                    driverObj.destroy();
                }
            }, 15);
        }
    });

    return {
        startTour: startTour
    };
})();
