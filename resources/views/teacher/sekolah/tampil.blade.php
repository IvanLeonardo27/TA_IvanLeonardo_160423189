@extends('layouts.app')

@section('title', 'Tampil Data Sekolah & Pengajar - BasaKula')

@section('content')
<div class="container-fluid py-4" style="max-width: 1240px;">
    {{-- Header Banner --}}
    <div class="card border-0 shadow-sm rounded-4 mb-4 overflow-hidden" style="background: linear-gradient(135deg, #16402E 0%, #1F523D 100%); color: #ffffff;">
        <div class="card-body p-4 d-flex align-items-center justify-content-between flex-wrap gap-3">
            <div>
                <h4 class="fw-bold text-white mb-1">Daftar Data Sekolah & Pengajar</h4>
                <p class="text-white-50 small mb-0">Menampilkan gabungan data Pengajar, Profil NIP, Kelas, dan Sekolah.</p>
            </div>
            <a href="{{ route('sekolah.index') }}" class="btn btn-light rounded-pill px-4 fw-bold">
                + Tambah Sekolah
            </a>
        </div>
    </div>

    {{-- Table Card --}}
    <div class="card border-0 shadow-sm rounded-4 overflow-hidden" style="background:#ffffff; border: 1px solid #E2E8F0 !important;">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0 text-nowrap">
                <thead class="bg-light border-bottom">
                    <tr>
                        <th class="ps-4 py-3.5 fw-bold text-dark">Nama Sekolah</th>
                        <th class="py-3.5 fw-bold text-dark">Nama Guru</th>
                        <th class="py-3.5 fw-bold text-dark">Jumlah Kelas</th>
                    </tr>
                </thead>
                <tbody>
                    @forelse($teacher as $t)
                    <tr>
                        {{-- 2. Nama & Email (Tabel users) --}}
                        <td class="py-3">
                            <div class="fw-bold text-dark">{{ $t->school_name ?? '-' }}</div>
                            <small class="text-muted">{{ $t->school_address ?? '-' }}</small>
                        </td>

                        {{-- 3. NIP (Tabel teacher_profiles) --}}
                        <td class="py-3">
                            <span class="font-monospace fw-semibold text-dark">
                                {{ $t->teacher_name ?? '-' }}
                            </span>
                        </td>

                        {{-- 5. Jumlah Kelas (Tabel classrooms) --}}
                        <td class="py-3">
                            <span class="badge bg-primary-subtle text-primary border px-3 py-1.5 rounded-pill fw-bold">
                                {{ $t->total_classrooms ?? 0 }} Kelas
                            </span>
                        </td>
                    </tr>
                    @empty
                    <tr>
                        <td colspan="5" class="text-center py-5 text-muted">
                            Belum ada data yang ditampilkan.
                        </td>
                    </tr>
                    @endforelse
                </tbody>
            </table>
        </div>
    </div>
</div>
@endsection