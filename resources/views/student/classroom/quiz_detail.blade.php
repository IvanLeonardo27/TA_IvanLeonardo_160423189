@extends('layouts.app')

@section('title', 'Detail Evaluasi / Quiz – ' . ($post->title ?? 'Quiz Kelas'))

@section('content')
<div class="container py-3" style="max-width: 920px;">
    {{-- Tombol Kembali --}}
    <div class="mb-3">
        <a href="{{ route('student.classroom.show', $classroom) }}" class="btn btn-light border rounded-pill px-3.5 py-2 fw-semibold shadow-xs d-inline-flex align-items-center gap-2 text-muted">
            <i class="fa-solid fa-arrow-left"></i>
            <span>Kembali ke Ruang Kelas</span>
        </a>
    </div>

    {{-- Flash Alert --}}
    @if(session('error'))
    <div class="alert alert-danger alert-dismissible fade show rounded-4 border-0 shadow-sm mb-4 p-3">
        <i class="fa-solid fa-circle-exclamation me-2"></i>{{ session('error') }}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    </div>
    @endif
    @if(session('info'))
    <div class="alert alert-info alert-dismissible fade show rounded-4 border-0 shadow-sm mb-4 p-3">
        <i class="fa-solid fa-circle-info me-2"></i>{{ session('info') }}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    </div>
    @endif

    {{-- Card Utama Detail Quiz --}}
    <div class="card border-0 shadow-sm rounded-4 overflow-hidden bg-white mb-4" style="border: 1px solid #E2E8F0 !important;">
        {{-- Hero Header Ungu --}}
        <div class="p-4 p-md-5 text-white position-relative overflow-hidden"
             style="background: linear-gradient(135deg, #7C3AED 0%, #5B21B6 100%);">
            <i class="fa-solid fa-clipboard-question position-absolute opacity-10 d-none d-sm-block"
               style="font-size: 11rem; right: -15px; bottom: -30px; pointer-events: none;"></i>
            <div class="position-relative" style="z-index: 2;">
                <div class="d-flex align-items-center gap-2 flex-wrap mb-2.5">
                    <span class="badge rounded-pill px-3 py-1.5 fw-bold" style="background: rgba(255,255,255,0.18); color: #fff;">
                        <i class="fa-solid fa-chalkboard-user me-1"></i>{{ $classroom->name ?? 'Ruang Kelas' }}
                    </span>
                    <span class="badge rounded-pill px-3 py-1.5 fw-bold" style="background: rgba(255,255,255,0.18); color: #fff;">
                        <i class="fa-solid fa-circle-question me-1"></i>Evaluasi / Quiz
                    </span>
                </div>
                <h2 class="fw-bold text-white mb-2">{{ $post->title ?? 'Evaluasi / Quiz Kelas' }}</h2>
                <p class="text-white-50 mb-0 small" style="max-width: 680px; line-height: 1.6;">
                    {{ $quiz->instructions ?: ($post->body ? strip_tags($post->body) : 'Bacalah setiap pertanyaan dengan teliti sebelum memilih jawaban yang paling tepat.') }}
                </p>
            </div>
        </div>

        {{-- Detail Informasi Quiz --}}
        <div class="card-body p-3 p-sm-4 p-md-5">
            <h6 class="fw-bold text-main mb-3 d-flex align-items-center gap-2">
                <i class="fa-solid fa-circle-info text-purple" style="color: #7C3AED;"></i>
                <span>Informasi & Ketentuan Evaluasi</span>
            </h6>

            <div class="row g-3 mb-4">
                <div class="col-6 col-md-3">
                    <div class="p-3 rounded-4 bg-light border h-100 text-center">
                        <div class="rounded-circle d-inline-flex align-items-center justify-content-center mb-2"
                             style="width: 42px; height: 42px; background: #EDE9FE; color: #7C3AED;">
                            <i class="fa-solid fa-list-ol"></i>
                        </div>
                        <small class="text-muted d-block fw-semibold" style="font-size: 0.74rem;">Jumlah Soal</small>
                        <div class="fw-bold text-dark fs-5">{{ $questionsCount }} <span class="small fw-normal text-muted">Soal</span></div>
                    </div>
                </div>
                <div class="col-6 col-md-3">
                    <div class="p-3 rounded-4 bg-light border h-100 text-center">
                        <div class="rounded-circle d-inline-flex align-items-center justify-content-center mb-2"
                             style="width: 42px; height: 42px; background: #FEF3C7; color: #D97706;">
                            <i class="fa-regular fa-clock"></i>
                        </div>
                        <small class="text-muted d-block fw-semibold" style="font-size: 0.74rem;">Durasi Waktu</small>
                        <div class="fw-bold text-dark fs-5">{{ $quiz->duration_minutes ?? 30 }} <span class="small fw-normal text-muted">Menit</span></div>
                    </div>
                </div>
                <div class="col-6 col-md-3">
                    <div class="p-3 rounded-4 bg-light border h-100 text-center">
                        <div class="rounded-circle d-inline-flex align-items-center justify-content-center mb-2"
                             style="width: 42px; height: 42px; background: #DCFCE7; color: #16A34A;">
                            <i class="fa-solid fa-trophy"></i>
                        </div>
                        <small class="text-muted d-block fw-semibold" style="font-size: 0.74rem;">Nilai Maksimal</small>
                        <div class="fw-bold text-dark fs-5">{{ $quiz->max_score ?? 100 }} <span class="small fw-normal text-muted">Poin</span></div>
                    </div>
                </div>
                <div class="col-6 col-md-3">
                    <div class="p-3 rounded-4 bg-light border h-100 text-center">
                        <div class="rounded-circle d-inline-flex align-items-center justify-content-center mb-2"
                             style="width: 42px; height: 42px; background: #E0F2FE; color: #0284C7;">
                            <i class="fa-solid fa-rotate-right"></i>
                        </div>
                        <small class="text-muted d-block fw-semibold" style="font-size: 0.74rem;">Kesempatan</small>
                        <div class="fw-bold text-dark fs-6 mt-1">
                            @if((int)$quiz->max_attempts === 1)
                                1x Pengerjaan
                            @elseif((int)$quiz->max_attempts > 1)
                                Maks. {{ $quiz->max_attempts }}x ({{ $attempts->count() }}/{{ $quiz->max_attempts }})
                            @else
                                Dapat Diulang
                            @endif
                        </div>
                    </div>
                </div>
            </div>

            {{-- Info Tenggat Waktu --}}
            @if($quiz->due_date)
            <div class="p-3 rounded-4 border mb-4 d-flex align-items-center justify-content-between flex-wrap gap-2 {{ $isOverdue ? 'bg-danger-subtle border-danger-subtle text-danger' : 'bg-light border-light-subtle text-dark' }}">
                <div class="d-flex align-items-center gap-2.5">
                    <i class="fa-regular {{ $isOverdue ? 'fa-calendar-xmark text-danger' : 'fa-calendar-check text-purple' }} fs-5" style="{{ $isOverdue ? '' : 'color:#7C3AED;' }}"></i>
                    <div>
                        <small class="d-block fw-bold" style="font-size: 0.76rem;">Batas Waktu Pengumpulan (Tenggat)</small>
                        <span class="fw-bold">{{ $quiz->due_date->translatedFormat('l, d F Y • H:i') }} WIB</span>
                    </div>
                </div>
                @if($isOverdue)
                    <span class="badge bg-danger text-white rounded-pill px-3 py-1.5 fw-bold">Tenggat Berakhir</span>
                @else
                    <span class="badge bg-success-subtle text-success border border-success-subtle rounded-pill px-3 py-1.5 fw-bold">Masih Dibuka</span>
                @endif
            </div>
            @endif

            {{-- Tata Tertib Pengerjaan --}}
            <div class="p-3.5 rounded-4 border mb-4" style="background: #FFFBEB; border-color: #FDE68A !important;">
                <h6 class="fw-bold text-dark mb-2 d-flex align-items-center gap-2" style="font-size: 0.9rem;">
                    <i class="fa-solid fa-shield-halved text-warning"></i>
                    <span>Tata Tertib Sebelum Memulai Kuis</span>
                </h6>
                <ul class="small text-muted mb-0 ps-3 d-flex flex-column gap-1.5" style="line-height: 1.55;">
                    <li>Setelah Anda menekan <strong>Ya, Mulai Kuis Sekarang</strong>, penghitung waktu mundur (timer) akan langsung berjalan.</li>
                    <li>Selama mengerjakan kuis, Anda <strong>tidak diperbolehkan menekan tombol Kembali (Back)</strong> atau berpindah menu sebelum menekan tombol <strong>Selesai & Kumpulkan</strong>.</li>
                    <li>Jika waktu pengerjaan habis, jawaban yang sudah dipilih akan dikumpulkan secara otomatis oleh sistem.</li>
                    <li>Pastikan koneksi internet dan perangkat Anda dalam kondisi stabil.</li>
                </ul>
            </div>

            {{-- Status / Tombol Aksi Utama --}}
            @if($questionsCount === 0)
                <div class="alert alert-warning rounded-4 border-0 mb-0 d-flex align-items-center gap-2">
                    <i class="fa-solid fa-folder-open fs-5"></i>
                    <span>Pengajar belum menambahkan soal pilihan ganda pada evaluasi ini.</span>
                </div>
            @elseif($hasReachedLimit && $existingAttempt)
                <div class="p-3.5 rounded-4 bg-success-subtle border border-success-subtle d-flex flex-column flex-sm-row align-items-start align-items-sm-center justify-content-between gap-3">
                    <div>
                        <div class="fw-bold text-success mb-1">
                            <i class="fa-solid fa-circle-check me-1"></i>Anda Telah Menyelesaikan Kuis Ini
                        </div>
                        <small class="text-dark">
                            Dikerjakan pada {{ ($existingAttempt->taken_at ?? $existingAttempt->created_at)->format('d M Y, H:i') }}
                            @if($quiz->show_score)
                                • Nilai Akhir: <strong>{{ $existingAttempt->score }} / {{ $quiz->max_score }}</strong>
                            @endif
                        </small>
                    </div>
                    <a href="{{ route('student.classroom.quiz.result', [$quiz, $existingAttempt]) }}" class="btn btn-success rounded-pill px-4 py-2 fw-bold text-white shadow-sm w-100 w-sm-auto">
                        <i class="fa-solid fa-square-poll-vertical me-1.5"></i>Lihat Hasil Evaluasi
                    </a>
                </div>
            @elseif($isOverdue)
                <div class="p-3.5 rounded-4 bg-danger-subtle border border-danger-subtle d-flex flex-column flex-sm-row align-items-start align-items-sm-center justify-content-between gap-3">
                    <div>
                        <div class="fw-bold text-danger mb-1">
                            <i class="fa-solid fa-clock-rotate-left me-1"></i>Batas Waktu Pengerjaan Telah Berakhir
                        </div>
                        <small class="text-dark">Kuis ini sudah ditutup dan tidak dapat dikerjakan lagi.</small>
                    </div>
                    @if($existingAttempt)
                    <a href="{{ route('student.classroom.quiz.result', [$quiz, $existingAttempt]) }}" class="btn btn-danger rounded-pill px-4 py-2 fw-bold text-white shadow-sm w-100 w-sm-auto">
                        <i class="fa-solid fa-square-poll-vertical me-1.5"></i>Lihat Hasil Sebelumnya
                    </a>
                    @endif
                </div>
            @else
                <div class="d-flex flex-column flex-sm-row align-items-stretch align-items-sm-center justify-content-between gap-2.5 pt-2 border-top">
                    <a href="{{ route('student.classroom.show', $classroom) }}" class="btn btn-light border rounded-pill px-4 py-2.5 fw-semibold text-muted order-2 order-sm-1">
                        <i class="fa-solid fa-arrow-left me-1.5"></i>Batal / Kembali
                    </a>
                    <button type="button" class="btn rounded-pill px-5 py-2.5 fw-bold text-white shadow-sm btn-bouncy order-1 order-sm-2"
                            style="background: linear-gradient(135deg, #7C3AED 0%, #6D28D9 100%);"
                            data-bs-toggle="modal" data-bs-target="#confirmStartQuizModal">
                        <i class="fa-solid fa-play me-2"></i>{{ $existingAttempt ? 'Ulangi Kerjakan Kuis' : 'Mulai Kerjakan Kuis' }}
                    </button>
                </div>
            @endif
        </div>
    </div>

    {{-- Riwayat Pengerjaan Sebelumnya (jika ada) --}}
    @if($attempts->isNotEmpty())
    <div class="card border-0 shadow-sm rounded-4 bg-white p-3 p-sm-4" style="border: 1px solid #E2E8F0 !important;">
        <h6 class="fw-bold text-main mb-3 d-flex align-items-center gap-2">
            <i class="fa-solid fa-clock-rotate-left text-purple" style="color: #7C3AED;"></i>
            <span>Riwayat Pengerjaan Anda ({{ $attempts->count() }} kali)</span>
        </h6>
        <div class="d-flex flex-column gap-2">
            @foreach($attempts as $idx => $att)
            <div class="p-3 rounded-4 bg-light border d-flex flex-column flex-sm-row align-items-start align-items-sm-center justify-content-between gap-2">
                <div>
                    <div class="fw-bold text-dark small">Percobaan #{{ $attempts->count() - $idx }}</div>
                    <small class="text-muted">
                        <i class="fa-regular fa-calendar me-1"></i>{{ ($att->taken_at ?? $att->created_at)->format('d M Y, H:i') }} WIB
                    </small>
                </div>
                <div class="d-flex align-items-center gap-2 w-100 w-sm-auto justify-content-between justify-content-sm-end">
                    @if($quiz->show_score)
                    <span class="badge rounded-pill px-3 py-1.5 fw-bold" style="background: #EDE9FE; color: #6D28D9;">
                        Nilai: {{ $att->score }} / {{ $quiz->max_score }}
                    </span>
                    @endif
                    <a href="{{ route('student.classroom.quiz.result', [$quiz, $att]) }}" class="btn btn-sm btn-outline-primary rounded-pill px-3 fw-semibold">
                        <i class="fa-solid fa-eye me-1"></i>Lihat Hasil
                    </a>
                </div>
            </div>
            @endforeach
        </div>
    </div>
    @endif
</div>

{{-- Modal Konfirmasi "Apakah Anda Yakin Ingin Memulai Kuis?" --}}
@if($canAttempt)
<div class="modal fade" id="confirmStartQuizModal" tabindex="-1" aria-labelledby="confirmStartQuizModalLabel" aria-hidden="true">
    <div class="modal-dialog modal-dialog-centered">
        <div class="modal-content border-0 shadow-lg rounded-4 overflow-hidden">
            <div class="p-1.5" style="background: linear-gradient(90deg, #7C3AED, #5B21B6);"></div>
            <div class="modal-body p-4 p-sm-5 text-center">
                <div class="mx-auto mb-3 rounded-circle d-flex align-items-center justify-content-center"
                     style="width: 72px; height: 72px; background: #EDE9FE; color: #7C3AED;">
                    <i class="fa-solid fa-circle-question fs-1"></i>
                </div>
                <h5 class="fw-bold text-main mb-2" id="confirmStartQuizModalLabel">Apakah Anda Yakin Ingin Memulai Kuis?</h5>
                <p class="text-muted small mb-3" style="line-height: 1.6;">
                    Anda akan memulai <strong>{{ $post->title ?? 'Evaluasi / Quiz' }}</strong> ({{ $questionsCount }} soal, durasi <strong>{{ $quiz->duration_minutes ?? 30 }} menit</strong>).
                </p>
                <div class="p-3 rounded-4 bg-warning-subtle border border-warning-subtle text-start small text-dark mb-4">
                    <i class="fa-solid fa-triangle-exclamation text-warning me-1.5"></i>
                    <strong>Perhatian:</strong> Setelah dimulai, waktu akan langsung berjalan dan Anda <strong>tidak dapat kembali (Back) atau keluar</strong> dari halaman kuis hingga menekan tombol <em>Selesai & Kumpulkan</em>.
                </div>
                <div class="d-flex flex-column-reverse flex-sm-row gap-2 justify-content-center">
                    <button type="button" class="btn btn-light border rounded-pill px-4 py-2.5 fw-semibold" data-bs-dismiss="modal">
                        Batal
                    </button>
                    <a href="{{ route('student.classroom.quiz.take', $quiz) }}" class="btn rounded-pill px-4 py-2.5 fw-bold text-white shadow-sm flex-grow-1"
                       style="background: linear-gradient(135deg, #7C3AED 0%, #6D28D9 100%);">
                        <i class="fa-solid fa-play me-2"></i>Ya, Mulai Kuis Sekarang
                    </a>
                </div>
            </div>
        </div>
    </div>
</div>
@endif
@endsection
