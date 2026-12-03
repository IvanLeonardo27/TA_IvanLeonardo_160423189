@extends('layouts.app')

@section('title', 'Tambah Sekolah')

@section('content')
    <div class="row justify-content-center animate__animated animate__fadeInUp">
        <div class="col-xl-8 col-lg-10">

            @if(session('success'))
                <div class="alert alert-success rounded-4 mb-3">
                    {{ session('success') }}
                </div>
            @endif

            <div class="card border-0 shadow-sm" style="border-radius:24px; overflow:hidden;">
                {{-- Preview Banner --}}
                <div id="bannerPreview" class="d-flex align-items-end px-4 px-md-5 pt-4 pb-3 position-relative text-white"
                    style="min-height:160px; background:{{ old('banner_color', '#059669') }}; transition:background .3s; overflow:hidden;">
                    <i id="bannerIconPreview" class="fa-solid fa-graduation-cap position-absolute opacity-15"
                        style="font-size:10rem; right:-10px; bottom:-20px; color:#ffffff; opacity:0.15 !important; pointer-events:none;"></i>
                    <h3 id="namePreview" class="fw-bold text-white mb-0 position-relative">Tambah Sekolah Baru</h3>
                </div>

                <div class="card-body p-4 p-md-5">
                    <form action="{{ route('group.store') }}" method="POST">
                        @csrf
                        <div class="row g-4">
                            <div class="col-12">
                                <label class="form-label fw-semibold">Nama Siswa <span class="text-danger">*</span></label>
                                <select name="student_id"
                                    class="form-select rounded-3 @error('student_id') is-invalid @enderror" required>
                                    <option value="" disabled {{ old('student_id') ? '' : 'selected' }}>-- Pilih Nama Siswa
                                        --</option>
                                    @foreach($students as $s)
                                        <option value="{{ $s->id }}" {{ old('student_id') == $s->id ? 'selected' : '' }}>
                                            {{ $s->student_name }}
                                        </option>
                                    @endforeach
                                </select>
                                @error('student_id')
                                <div class="invalid-feedback">{{ $message }}</div>@enderror
                            </div>

                            <!-- <div class="col-12">
                                <label class="form-label fw-semibold">Roles <span class="text-danger">*</span></label>
                                <select name="roles" class="form-select rounded-3 @error('roles') is-invalid @enderror"
                                    required>
                                    <option value="" disabled {{ old('roles') ? '' : 'selected' }}>-- Pilih Nama Siswa --
                                    </option>
                                    @foreach(\App\Models\StudentProfile::ROLES as $role)
                                        <option value="{{ $role }}" {{ old('roles') === $role ? 'selected' : '' }}>{{ $role }}
                                        </option>
                                    @endforeach
                                </select>
                                @error('roles')
                                <div class="invalid-feedback">{{ $message }}</div>@enderror
                            </div> -->

                            <div class="col-12">
                                <label class="form-label fw-semibold d-block mb-2">Pilih Role <span
                                        class="text-danger">*</span></label>

                                <div class="d-flex flex-wrap gap-2">
                                    @foreach(\App\Models\StudentProfile::ROLES as $role)
                                        <input type="radio" class="btn-check" name="roles" id="role_btn_{{ $loop->index }}"
                                            value="{{ $role }}" {{ old('roles') === $role ? 'checked' : '' }} autocomplete="off"
                                            required>
                                        <label class="btn btn-outline-success rounded-pill px-4 py-2 fw-semibold"
                                            for="role_btn_{{ $loop->index }}">
                                            {{ $role }}
                                        </label>
                                    @endforeach
                                </div>

                                @error('roles')
                                    <div class="text-danger small mt-2">{{ $message }}</div>
                                @enderror
                            </div>
                        </div>

                        <div class="d-flex gap-3 mt-5">
                            <a href="{{ route('group.index') }}" class="btn btn-light rounded-pill px-4 py-2">Batal</a>
                            <button type="submit"
                                class="btn btn-primary rounded-pill px-5 py-2 btn-bouncy fw-semibold shadow">
                                <i class="fa-solid fa-check me-2"></i>Tambah Grup
                            </button>
                        </div>
                    </form>
                </div>
            </div>

            <div class="card border-0 shadow-sm mt-4" style="border-radius: 20px; overflow: hidden; background: #ffffff;">
                <div class="card-header bg-white py-3 px-4 border-bottom d-flex align-items-center justify-content-between">
                    <h5 class="fw-bold mb-0 text-dark">
                        <i class="fa-solid fa-users text-primary me-2"></i>Daftar Anggota Grup
                    </h5>
                    <span class="badge bg-light text-secondary border px-3 py-1.5 rounded-pill">
                        Total: {{ $class_groups->count() }} Anggota
                    </span>
                </div>

                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0 text-nowrap">
                        <thead class="bg-light border-bottom">
                            <tr>
                                <th class="ps-4 py-3 fw-bold text-dark" style="width: 70px;">No</th>
                                <th class="py-3 fw-bold text-dark">Nama Siswa</th>
                                <th class="py-3 fw-bold text-dark">Role</th>
                            </tr>
                        </thead>
                        <tbody>
                            @forelse($class_groups as $index => $group)
                                <tr>
                                    <td class="ps-4 py-3 text-muted">{{ $index + 1 }}</td>
                                    <td class="py-3 fw-bold text-dark">
                                        {{ $group->student->name ?? '-' }}
                                    </td>
                                    <td class="py-3">
                                        <span
                                            class="badge bg-primary-subtle text-primary border px-3 py-1.5 rounded-pill fw-semibold">
                                            {{ $group->roles }}
                                        </span>
                                    </td>
                                </tr>
                            @empty
                                <tr>
                                    <td colspan="3" class="text-center py-5 text-muted">
                                        Belum ada data anggota grup yang tersimpan.
                                    </td>
                                </tr>
                            @endforelse
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>
@endsection

@push('scripts')
    <script>
        const nameInput = document.getElementById('nameInput');
        const namePrev = document.getElementById('namePreview');

        if (nameInput && namePrev) {
            nameInput.addEventListener('input', () => namePrev.textContent = nameInput.value || 'Tambah Group Baru');
        }
    </script>
@endpush