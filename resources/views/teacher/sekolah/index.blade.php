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
                <form action="{{ route('sekolah.store') }}" method="POST">
                    @csrf
                    <div class="row g-4">
                        <div class="col-12">
                            <label class="form-label fw-semibold">Nama Sekolah <span class="text-danger">*</span></label>
                            <input type="text" name="school_name" id="nameInput"
                                   class="form-control form-control-lg rounded-4 border-0 bg-light @error('school_name') is-invalid @enderror"
                                   placeholder="Contoh: Sekolah Dasar Negeri 1"
                                   value="{{ old('school_name') }}" required>
                            @error('school_name')<div class="invalid-feedback">{{ $message }}</div>@enderror
                        </div>

                        <div class="col-12">
                            <label class="form-label fw-semibold">Alamat Sekolah <span class="text-danger">*</span></label>
                            <textarea name="school_address" rows="3"
                                      class="form-control rounded-4 border-0 bg-light @error('school_address') is-invalid @enderror"
                                      placeholder="Jalan ......" required>{{ old('school_address') }}</textarea>
                            @error('school_address')<div class="invalid-feedback">{{ $message }}</div>@enderror
                        </div>
                    </div> 

                    <div class="d-flex gap-3 mt-5">
                        <a href="{{ route('sekolah.index') }}" class="btn btn-light rounded-pill px-4 py-2">Batal</a>
                        <button type="submit" class="btn btn-primary rounded-pill px-5 py-2 btn-bouncy fw-semibold shadow">
                            <i class="fa-solid fa-check me-2"></i>Tambah Sekolah
                        </button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
@endsection

@push('scripts')
<script>
    const nameInput = document.getElementById('nameInput');
    const namePrev  = document.getElementById('namePreview');

    if (nameInput && namePrev) {
        nameInput.addEventListener('input', () => namePrev.textContent = nameInput.value || 'Tambah Sekolah Baru');
    }
</script>
@endpush