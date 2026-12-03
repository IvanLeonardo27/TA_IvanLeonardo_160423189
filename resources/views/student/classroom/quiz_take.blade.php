@extends('layouts.app')

@section('title', 'Mengerjakan Evaluasi / Quiz Kelas')

@section('content')
<div class="row g-4">
    <!-- Main Content Area (Soal per Halaman) -->
    <div class="col-lg-8">
        
        <!-- Header Quiz Card -->
        <div class="card border-0 shadow-sm rounded-4 p-4 mb-4 bg-white border-start border-4" style="border-color:#8B5CF6 !important;">
            <div class="d-flex justify-content-between align-items-center flex-wrap gap-2">
                <div>
                    <span class="badge rounded-pill px-3 py-1 text-white fw-bold mb-2" style="background:#8B5CF6;">
                        <i class="fa-solid fa-pen-to-square me-1"></i> {{ $classroom->name ?? 'Kelas' }}
                    </span>
                    <h4 class="fw-bold text-main m-0">{{ $post->title ?? 'Evaluasi / Quiz' }}</h4>
                    <p class="text-muted small m-0 mt-1">{{ $quiz->instructions ?? 'Bacalah setiap soal dengan teliti dan pilih satu jawaban yang paling tepat.' }}</p>
                </div>
            </div>
        </div>

        @if($questions->isEmpty())
        <div class="card border-0 shadow-sm rounded-4 p-5 text-center bg-white">
            <i class="fa-solid fa-folder-open text-muted mb-3" style="font-size:3rem;"></i>
            <h5 class="fw-bold text-main">Belum Ada Soal Tersedia</h5>
            <p class="text-muted">Pengajar belum menambahkan soal pilihan ganda pada evaluasi ini.</p>
            <div class="d-flex justify-content-center gap-2">
                <a href="{{ route('student.classroom.show', $classroom) }}" class="btn rounded-pill px-4 text-white fw-bold" style="background:#8B5CF6;">
                    <i class="fa-solid fa-arrow-left me-2"></i> Kembali ke Ruang Kelas
                </a>
            </div>
        </div>
        @else
        <form action="{{ route('student.classroom.quiz.submit', $quiz) }}" method="POST" id="quizForm">
            @csrf
            <input type="hidden" name="started_at" value="{{ now()->toIso8601String() }}">

            <!-- Question Cards Container (Single Page View) -->
            <div id="questionsWrapper">
                @foreach($questions as $qIndex => $q)
                <div class="card border-0 shadow-sm rounded-4 p-4 bg-white question-slide {{ $qIndex === 0 ? '' : 'd-none' }}" id="slide-{{ $qIndex }}" data-index="{{ $qIndex }}" data-qid="{{ $q->id }}">
                    <div class="d-flex align-items-center justify-content-between mb-4 border-bottom pb-3">
                        <span class="badge rounded-pill px-3.5 py-2 fw-bold text-white fs-6 shadow-sm" style="background:#8B5CF6;">
                            Soal {{ $qIndex + 1 }} dari {{ $questions->count() }}
                        </span>
                        <span class="small text-purple fw-bold bg-purple bg-opacity-10 px-3 py-1.5 rounded-pill" style="color:#8B5CF6;">
                            <i class="fa-solid fa-star me-1"></i>Pilihan Ganda
                        </span>
                    </div>

                    <h5 class="fw-bold text-main mb-4 lh-base" style="white-space: pre-line; font-size:1.15rem;">
                        {{ $q->question }}
                    </h5>

                    @if(!empty($q->image_path))
                    <div class="mb-4 text-center text-md-start">
                        <a href="{{ asset('storage/' . $q->image_path) }}" target="_blank" title="Klik untuk memperbesar gambar">
                            <img src="{{ asset('storage/' . $q->image_path) }}" alt="Gambar Soal {{ $qIndex + 1 }}" class="img-fluid rounded-4 border shadow-sm" style="max-height: 320px; object-fit: contain; background: #fff;">
                        </a>
                        <div class="mt-1.5">
                            <small class="text-muted" style="font-size:0.75rem;"><i class="fa-solid fa-magnifying-glass-plus me-1"></i>Klik gambar untuk melihat ukuran penuh</small>
                        </div>
                    </div>
                    @endif

                    <div class="d-flex flex-column gap-3 mb-2">
                        @if(is_array($q->options))
                            @foreach($q->options as $optIndex => $optText)
                            @php $letter = chr(65 + $optIndex); @endphp
                            <div class="option-card-wrapper position-relative">
                                <input type="radio" name="answers[{{ $q->id }}]" id="opt_{{ $q->id }}_{{ $optIndex }}" value="{{ $optIndex }}" class="btn-check option-radio-input" data-qindex="{{ $qIndex }}">
                                <label for="opt_{{ $q->id }}_{{ $optIndex }}" class="btn w-100 text-start p-3.5 rounded-4 d-flex align-items-center gap-3 option-custom-card shadow-sm border">
                                    <div class="letter-circle rounded-circle d-flex align-items-center justify-content-center fw-bold fs-6 shadow-sm flex-shrink-0">
                                        {{ $letter }}
                                    </div>
                                    <div class="fw-medium text-main fs-6 flex-grow-1">
                                        {{ $optText }}
                                    </div>
                                    <div class="check-icon-box rounded-circle d-flex align-items-center justify-content-center opacity-0 flex-shrink-0">
                                        <i class="fa-solid fa-check text-white" style="font-size:0.85rem;"></i>
                                    </div>
                                </label>
                            </div>
                            @endforeach
                        @endif
                    </div>
                </div>
                @endforeach
            </div>

            <!-- Single Page Quiz Navigation Controls -->
            <div class="card border-0 shadow-sm rounded-4 p-3 p-sm-4 mt-4 bg-white">
                <div class="d-flex flex-wrap justify-content-between align-items-center gap-2">
                    <button type="button" id="prevBtn" class="btn btn-light rounded-pill px-3 px-sm-4 py-2 py-sm-2.5 fw-bold text-muted border border-2 shadow-sm d-none text-nowrap">
                        <i class="fa-solid fa-arrow-left me-1 me-sm-2"></i>Sebelumnya
                    </button>
                    <div class="text-muted small fw-semibold order-3 order-sm-2 mx-auto mx-sm-0 my-1 my-sm-0 text-nowrap" id="pageIndicator">
                        Halaman <span id="currentNum">1</span> / {{ $questions->count() }}
                    </div>
                    <button type="button" id="nextBtn" class="btn rounded-pill px-3 px-sm-4 py-2 py-sm-2.5 fw-bold text-white shadow-sm btn-bouncy ms-auto ms-sm-0 order-2 order-sm-3 text-nowrap" style="background:#8B5CF6;">
                        Selanjutnya <i class="fa-solid fa-arrow-right ms-1 ms-sm-2"></i>
                    </button>
                    <button type="button" id="submitBtn" class="btn rounded-pill px-3 px-sm-4.5 py-2 py-sm-2.5 fw-bold text-white shadow-sm btn-bouncy bg-success border-0 d-none ms-auto ms-sm-0 order-2 order-sm-3 text-nowrap">
                        <i class="fa-solid fa-circle-check me-1 me-sm-2"></i>Selesai & Kumpulkan
                    </button>
                </div>
            </div>
        </form>

        <!-- Modal Peringatan Soal Belum Terjawab -->
        <div class="modal fade" id="unansweredWarningModal" tabindex="-1" aria-hidden="true">
            <div class="modal-dialog modal-dialog-centered">
                <div class="modal-content border-0 shadow-lg rounded-4 overflow-hidden">
                    <div class="p-1.5" style="background: linear-gradient(90deg, #F59E0B, #EF4444);"></div>
                    <div class="modal-body p-4 p-sm-5 text-center">
                        <div class="mx-auto mb-3 rounded-circle d-flex align-items-center justify-content-center"
                             style="width: 72px; height: 72px; background: #FEF3C7; color: #D97706;">
                            <i class="fa-solid fa-triangle-exclamation fs-1"></i>
                        </div>
                        <h5 class="fw-bold text-main mb-2">Soal Belum Terjawab Semua!</h5>
                        <p class="text-muted small mb-3">
                            Masih terdapat <strong class="text-danger" id="unansweredCountText">0 soal</strong> yang belum Anda jawab. Pastikan seluruh soal telah dijawab agar nilai Anda maksimal.
                        </p>

                        <div class="bg-light rounded-4 p-3 mb-4 text-start border">
                            <div class="small fw-bold text-muted mb-2">
                                <i class="fa-solid fa-list-ol me-1 text-warning"></i>Nomor soal yang belum dijawab (klik untuk menuju soal):
                            </div>
                            <div class="d-flex flex-wrap gap-2" id="unansweredListContainer"></div>
                        </div>

                        <div class="d-flex flex-column flex-sm-row gap-2 justify-content-center">
                            <button type="button" id="goToFirstUnansweredBtn" class="btn rounded-pill px-4 py-2.5 fw-bold text-white shadow-sm flex-grow-1" style="background:#8B5CF6;">
                                <i class="fa-solid fa-pen-to-square me-2"></i>Lengkapi Jawaban Dulu
                            </button>
                            <button type="button" id="forceSubmitBtn" class="btn btn-outline-danger rounded-pill px-4 py-2.5 fw-semibold">
                                Tetap Kumpulkan
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Modal Konfirmasi Semua Soal Sudah Terjawab -->
        <div class="modal fade" id="confirmSubmitModal" tabindex="-1" aria-hidden="true">
            <div class="modal-dialog modal-dialog-centered">
                <div class="modal-content border-0 shadow-lg rounded-4 overflow-hidden">
                    <div class="p-1.5" style="background: linear-gradient(90deg, #10B981, #059669);"></div>
                    <div class="modal-body p-4 p-sm-5 text-center">
                        <div class="mx-auto mb-3 rounded-circle d-flex align-items-center justify-content-center"
                             style="width: 72px; height: 72px; background: #DCFCE7; color: #16A34A;">
                            <i class="fa-solid fa-circle-check fs-1"></i>
                        </div>
                        <h5 class="fw-bold text-main mb-2">Kumpulkan Evaluasi Sekarang?</h5>
                        <p class="text-muted small mb-4">
                            Seluruh soal (<strong>{{ $questions->count() }} soal</strong>) telah terjawab. Apakah Anda yakin ingin menyelesaikan dan mengumpulkan jawaban sekarang?
                        </p>
                        <div class="d-flex flex-column flex-sm-row gap-2 justify-content-center">
                            <button type="button" class="btn btn-light border rounded-pill px-4 py-2.5 fw-semibold" data-bs-dismiss="modal">
                                Periksa Kembali
                            </button>
                            <button type="button" id="confirmFinalSubmitBtn" class="btn btn-success rounded-pill px-4 py-2.5 fw-bold text-white shadow-sm flex-grow-1">
                                <i class="fa-solid fa-paper-plane me-2"></i>Ya, Kumpulkan Sekarang
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Modal Peringatan Kunci Halaman Kuis (Cegah Back / Keluar Tab) -->
        <div class="modal fade" id="quizBackLockModal" tabindex="-1" data-bs-backdrop="static" data-bs-keyboard="false" aria-hidden="true">
            <div class="modal-dialog modal-dialog-centered">
                <div class="modal-content border-0 shadow-lg rounded-4 overflow-hidden">
                    <div class="p-1.5" style="background: linear-gradient(90deg, #EF4444, #DC2626);"></div>
                    <div class="modal-body p-4 p-sm-5 text-center">
                        <div class="mx-auto mb-3 rounded-circle d-flex align-items-center justify-content-center"
                             style="width: 72px; height: 72px; background: #FEE2E2; color: #DC2626;">
                            <i class="fa-solid fa-lock fs-1"></i>
                        </div>
                        <h5 class="fw-bold text-main mb-2">Tidak Dapat Keluar Saat Kuis Berlangsung!</h5>
                        <p class="text-muted small mb-4" style="line-height: 1.6;">
                            Anda sedang mengerjakan evaluasi. Tombol <strong>Kembali (Back)</strong> dan navigasi keluar halaman dikunci hingga Anda menyelesaikan dan mengumpulkan jawaban kuis.
                        </p>
                        <div class="d-flex flex-column flex-sm-row gap-2 justify-content-center">
                            <button type="button" class="btn rounded-pill px-4 py-2.5 fw-bold text-white shadow-sm flex-grow-1" style="background:#8B5CF6;" data-bs-dismiss="modal">
                                <i class="fa-solid fa-pen-to-square me-2"></i>Lanjutkan Mengerjakan Kuis
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        @endif

    </div>

    <!-- Sidebar Right: Modern Countdown Timer & Question Grid Navigation -->
    <div class="col-lg-4">
        <div class="sticky-top" style="top: 20px; z-index: 100;">
            
            <!-- Modern Countdown Timer Card -->
            <div class="card border-0 shadow-sm rounded-4 p-4 mb-4 text-center text-white overflow-hidden position-relative" id="timerCard" style="background: linear-gradient(135deg, #8B5CF6 0%, #6D28D9 100%); transition: all 0.5s ease;">
                <div class="position-absolute opacity-10" style="right:-10px; bottom:-10px; font-size:6rem;">
                    <i class="fa-solid fa-stopwatch"></i>
                </div>
                <div class="small fw-semibold text-white-50 text-uppercase tracking-wider mb-1">
                    <i class="fa-regular fa-clock me-1"></i> Sisa Waktu Pengerjaan
                </div>
                <div class="display-5 fw-extrabold font-monospace my-1 tracking-tight" id="timerDisplay">
                    00:00:00
                </div>
                <div class="progress rounded-pill bg-white bg-opacity-25 mt-2" style="height: 6px;">
                    <div class="progress-bar bg-white rounded-pill" id="timerProgress" role="progressbar" style="width: 100%; transition: width 1s linear;"></div>
                </div>
            </div>

            <!-- Modern Question Grid Navigator -->
            <div class="card border-0 shadow-sm rounded-4 p-4 bg-white">
                <div class="d-flex align-items-center justify-content-between mb-3 border-bottom pb-2">
                    <h6 class="fw-bold text-main m-0"><i class="fa-solid fa-grip me-2 text-purple" style="color:#8B5CF6;"></i>Navigasi Soal</h6>
                    <span class="badge rounded-pill bg-light text-dark border font-monospace" id="answeredCountBadge">0 / {{ $questions->count() }} Terjawab</span>
                </div>
                
                <div class="row g-2" id="navGrid">
                    @foreach($questions as $qIndex => $q)
                    <div class="col-3">
                        <button type="button" class="btn w-100 rounded-3 font-monospace fw-bold py-2.5 nav-grid-btn {{ $qIndex === 0 ? 'active-grid' : '' }}" data-target="{{ $qIndex }}" id="nav-btn-{{ $qIndex }}" style="font-size:0.95rem;">
                            {{ $qIndex + 1 }}
                        </button>
                    </div>
                    @endforeach
                </div>

                <hr class="my-3">

                <!-- Legend Indicator -->
                <div class="d-flex align-items-center justify-content-between small text-muted px-1">
                    <div class="d-flex align-items-center gap-1.5">
                        <span class="d-inline-block rounded-circle" style="width:10px;height:10px;background:#8B5CF6;"></span>
                        <span>Aktif</span>
                    </div>
                    <div class="d-flex align-items-center gap-1.5">
                        <span class="d-inline-block rounded-circle bg-success" style="width:10px;height:10px;"></span>
                        <span>Terjawab</span>
                    </div>
                    <div class="d-flex align-items-center gap-1.5">
                        <span class="d-inline-block rounded-circle bg-light border" style="width:10px;height:10px;"></span>
                        <span>Belum</span>
                    </div>
                </div>
            </div>

        </div>
    </div>
</div>

<style>
.option-custom-card {
    background-color: #F8FAFC;
    border-color: #E2E8F0 !important;
    transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
}

.letter-circle {
    width: 38px;
    height: 38px;
    background-color: #FFFFFF;
    color: #475569;
    border: 1px solid #CBD5E1;
    transition: all 0.25s ease;
}

.check-icon-box {
    width: 26px;
    height: 26px;
    background-color: #8B5CF6;
    transition: all 0.25s ease;
}

.option-custom-card:hover {
    background-color: #F3E8FF !important;
    border-color: #C084FC !important;
    transform: translateY(-2px);
}

.option-custom-card:hover .letter-circle {
    background-color: #8B5CF6;
    color: #FFFFFF;
    border-color: #8B5CF6;
}

.option-radio-input:checked + .option-custom-card {
    background-color: #F3E8FF !important;
    border-color: #8B5CF6 !important;
    box-shadow: 0 4px 14px 0 rgba(139, 92, 246, 0.2) !important;
}

.option-radio-input:checked + .option-custom-card .letter-circle {
    background-color: #8B5CF6;
    color: #FFFFFF;
    border-color: #8B5CF6;
}

.option-radio-input:checked + .option-custom-card .check-icon-box {
    opacity: 1 !important;
}

/* Nav Grid Buttons Styling */
.nav-grid-btn {
    background-color: #F1F5F9;
    color: #475569;
    border: 1px solid #E2E8F0;
    transition: all 0.2s ease;
}

.nav-grid-btn:hover {
    background-color: #E2E8F0;
}

.nav-grid-btn.active-grid {
    background-color: #8B5CF6 !important;
    color: #FFFFFF !important;
    border-color: #8B5CF6 !important;
    box-shadow: 0 4px 10px rgba(139, 92, 246, 0.3);
}

.nav-grid-btn.answered-grid:not(.active-grid) {
    background-color: #10B981 !important;
    color: #FFFFFF !important;
    border-color: #10B981 !important;
}

/* Warning Pulse Animation for Timer < 1 minute */
@keyframes warningPulse {
    0% { transform: scale(1); }
    50% { transform: scale(1.02); }
    100% { transform: scale(1); }
}

.timer-warning-active {
    background: linear-gradient(135deg, #EF4444 0%, #B91C1C 100%) !important;
    animation: warningPulse 1.2s infinite ease-in-out;
}
</style>

@push('scripts')
<script>
document.addEventListener('DOMContentLoaded', function() {
    const totalQuestions = {{ $questions->count() }};
    if (totalQuestions === 0) return;

    let currentIndex = 0;
    const slides     = document.querySelectorAll('.question-slide');
    const prevBtn    = document.getElementById('prevBtn');
    const nextBtn    = document.getElementById('nextBtn');
    const submitBtn  = document.getElementById('submitBtn');
    const currentNum = document.getElementById('currentNum');
    const navButtons = document.querySelectorAll('.nav-grid-btn');
    const quizForm   = document.getElementById('quizForm');

    // 1. Single Page Question Navigation Engine
    function goToSlide(index) {
        if (index < 0 || index >= totalQuestions) return;

        slides[currentIndex].classList.add('d-none');
        slides[index].classList.remove('d-none');

        navButtons[currentIndex].classList.remove('active-grid');
        navButtons[index].classList.add('active-grid');

        currentIndex = index;
        currentNum.textContent = currentIndex + 1;

        // Button Visibility Logic
        prevBtn.classList.toggle('d-none', currentIndex === 0);
        if (currentIndex === totalQuestions - 1) {
            nextBtn.classList.add('d-none');
            submitBtn.classList.remove('d-none');
        } else {
            nextBtn.classList.remove('d-none');
            submitBtn.classList.add('d-none');
        }

        window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    // Call goToSlide on init to properly handle single question quizzes (1 of 1)
    goToSlide(0);

    prevBtn.addEventListener('click', () => goToSlide(currentIndex - 1));
    nextBtn.addEventListener('click', () => goToSlide(currentIndex + 1));

    navButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const target = parseInt(btn.dataset.target);
            goToSlide(target);
        });
    });

    // 2. Answer Change Handler (Update Nav Grid Color to Green)
    const radioInputs = document.querySelectorAll('.option-radio-input');
    radioInputs.forEach(radio => {
        radio.addEventListener('change', function() {
            const qIndex = this.dataset.qindex;
            const navBtn = document.getElementById(`nav-btn-${qIndex}`);
            if (navBtn) {
                navBtn.classList.add('answered-grid');
            }
            updateAnsweredCount();
        });
    });

    function updateAnsweredCount() {
        const answered = document.querySelectorAll('.nav-grid-btn.answered-grid').length;
        document.getElementById('answeredCountBadge').textContent = `${answered} / ${totalQuestions} Terjawab`;
    }

    // 2b. Peringatan Sebelum Kumpulkan Jika Masih Ada Soal Belum Terjawab
    let isSubmittingConfirmed = false;
    const unansweredModalEl      = document.getElementById('unansweredWarningModal');
    const confirmSubmitModalEl   = document.getElementById('confirmSubmitModal');
    const unansweredCountText    = document.getElementById('unansweredCountText');
    const unansweredListContainer = document.getElementById('unansweredListContainer');
    const goToFirstUnansweredBtn = document.getElementById('goToFirstUnansweredBtn');
    const forceSubmitBtn         = document.getElementById('forceSubmitBtn');
    const confirmFinalSubmitBtn  = document.getElementById('confirmFinalSubmitBtn');

    function getUnansweredIndices() {
        const unanswered = [];
        slides.forEach((slide, idx) => {
            const checked = slide.querySelector('input.option-radio-input:checked, input.option-checkbox-input:checked');
            if (!checked) {
                unanswered.push(idx);
            }
        });
        return unanswered;
    }

    function handleAttemptSubmit() {
        const unansweredIndices = getUnansweredIndices();

        if (unansweredIndices.length > 0) {
            unansweredCountText.textContent = `${unansweredIndices.length} dari ${totalQuestions} soal`;
            unansweredListContainer.innerHTML = '';

            unansweredIndices.forEach(qIdx => {
                const badgeBtn = document.createElement('button');
                badgeBtn.type = 'button';
                badgeBtn.className = 'btn btn-sm btn-outline-warning text-dark fw-bold rounded-pill px-3 py-1';
                badgeBtn.innerHTML = `<i class="fa-solid fa-circle-question me-1 text-warning"></i>Soal ${qIdx + 1}`;
                badgeBtn.addEventListener('click', () => {
                    const modalInstance = bootstrap.Modal.getInstance(unansweredModalEl);
                    if (modalInstance) modalInstance.hide();
                    goToSlide(qIdx);
                });
                unansweredListContainer.appendChild(badgeBtn);
            });

            goToFirstUnansweredBtn.onclick = () => {
                const modalInstance = bootstrap.Modal.getInstance(unansweredModalEl);
                if (modalInstance) modalInstance.hide();
                goToSlide(unansweredIndices[0]);
            };

            const modal = bootstrap.Modal.getOrCreateInstance(unansweredModalEl);
            modal.show();
        } else {
            const modal = bootstrap.Modal.getOrCreateInstance(confirmSubmitModalEl);
            modal.show();
        }
    }

    if (submitBtn) {
        submitBtn.addEventListener('click', function(e) {
            e.preventDefault();
            handleAttemptSubmit();
        });
    }

    if (forceSubmitBtn) {
        forceSubmitBtn.addEventListener('click', function() {
            unlockQuizNavigation();
            isSubmittingConfirmed = true;
            radioInputs.forEach(r => r.removeAttribute('required'));
            quizForm.submit();
        });
    }

    if (confirmFinalSubmitBtn) {
        confirmFinalSubmitBtn.addEventListener('click', function() {
            unlockQuizNavigation();
            isSubmittingConfirmed = true;
            radioInputs.forEach(r => r.removeAttribute('required'));
            quizForm.submit();
        });
    }

    quizForm.addEventListener('submit', function(e) {
        if (!isSubmittingConfirmed) {
            e.preventDefault();
            handleAttemptSubmit();
        }
    });

    // 2c. KUNCI TOMBOL BACK & NAVIGASI KELUAR TAB SELAMA KUIS BERLANGSUNG
    let isQuizLockActive = true;
    window.BASAKULA_QUIZ_LOCK_ACTIVE = true;
    const quizBackLockModalEl = document.getElementById('quizBackLockModal');

    function showQuizLockWarning() {
        if (!quizBackLockModalEl) return;
        const lockModal = bootstrap.Modal.getOrCreateInstance(quizBackLockModalEl);
        lockModal.show();
    }

    function unlockQuizNavigation() {
        isQuizLockActive = false;
        window.BASAKULA_QUIZ_LOCK_ACTIVE = false;
    }

    // Tanam state history ganda agar tombol Back browser / gesture swipe back tidak keluar dari tab kuis
    try {
        window.history.replaceState({ quizLocked: true, guard: 0 }, '', window.location.href);
        window.history.pushState({ quizLocked: true, guard: 1 }, '', window.location.href);
    } catch (e) {}

    window.addEventListener('popstate', function(e) {
        if (isQuizLockActive && !isSubmittingConfirmed) {
            try {
                window.history.pushState({ quizLocked: true, guard: Date.now() }, '', window.location.href);
            } catch (err) {}
            showQuizLockWarning();
        }
    });

    // Cegah klik semua tautan navigasi keluar halaman (sidebar, navbar, breadcrumb, dll.)
    document.addEventListener('click', function(e) {
        if (!isQuizLockActive || isSubmittingConfirmed) return;
        const link = e.target.closest('a[href]');
        if (!link) return;

        const href = link.getAttribute('href') || '';
        // Izinkan link memperbesar gambar soal (target="_blank") dan anchor kosong (#)
        if (href === '#' || href.startsWith('javascript:') || link.closest('#questionsWrapper')) {
            return;
        }

        e.preventDefault();
        e.stopImmediatePropagation();
        showQuizLockWarning();
    }, true);

    // Cegah shortcut keyboard Back (Alt+ArrowLeft / Backspace di luar input)
    document.addEventListener('keydown', function(e) {
        if (!isQuizLockActive || isSubmittingConfirmed) return;
        if ((e.altKey && e.key === 'ArrowLeft') || (e.key === 'Backspace' && !['INPUT', 'TEXTAREA'].includes(document.activeElement?.tagName))) {
            e.preventDefault();
            showQuizLockWarning();
        }
    });

    // Peringatan native browser jika tab ditutup / di-refresh paksa
    window.addEventListener('beforeunload', function(e) {
        if (isQuizLockActive && !isSubmittingConfirmed) {
            e.preventDefault();
            e.returnValue = 'Kuis sedang berlangsung. Anda yakin ingin meninggalkan halaman?';
            return e.returnValue;
        }
    });

    // 3. Countdown Timer Engine with Auto-Submit & <1m Red Alert
    @php
        $calcSeconds = ($quiz->duration_minutes ?? 30) * 60;
        if ($quiz->due_date) {
            $secondsUntilDue = max(0, (int) now()->diffInSeconds($quiz->due_date, false));
            $calcSeconds = min($calcSeconds, $secondsUntilDue);
        }
    @endphp
    let totalSeconds = {{ $calcSeconds }};
    const initialSeconds = {{ max(1, ($quiz->duration_minutes ?? 30) * 60) }};

    const timerDisplay  = document.getElementById('timerDisplay');
    const timerCard     = document.getElementById('timerCard');
    const timerProgress = document.getElementById('timerProgress');

    function updateTimer() {
        if (totalSeconds <= 0) {
            clearInterval(timerInterval);
            timerDisplay.textContent = "00:00:00";
            unlockQuizNavigation();
            isSubmittingConfirmed = true;
            alert("⏰ Waktu pengerjaan kuis telah habis! Jawaban Anda akan dikumpulkan otomatis.");
            // Remove required attribute before auto submit to ensure form sends
            radioInputs.forEach(r => r.removeAttribute('required'));
            quizForm.submit();
            return;
        }

        const hrs  = Math.floor(totalSeconds / 3600);
        const mins = Math.floor((totalSeconds % 3600) / 60);
        const secs = totalSeconds % 60;

        const format = (n) => String(n).padStart(2, '0');
        timerDisplay.textContent = `${format(hrs)}:${format(mins)}:${format(secs)}`;

        // Update progress bar
        const pct = (totalSeconds / initialSeconds) * 100;
        timerProgress.style.width = `${pct}%`;

        // Check if remaining time < 60 seconds (1 minute warning) -> TURN RED
        if (totalSeconds <= 60 && !timerCard.classList.contains('timer-warning-active')) {
            timerCard.classList.add('timer-warning-active');
        }

        totalSeconds--;
    }

    updateTimer();
    const timerInterval = setInterval(updateTimer, 1000);
});
</script>
@endpush
@endsection
