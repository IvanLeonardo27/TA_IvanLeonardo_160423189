<?php

use App\Http\Controllers\CustomerQuizAttemptController;
use App\Http\Controllers\CustomerTranslateController;
use App\Http\Controllers\ProfileController;
use App\Http\Controllers\ClassroomCommentController;
use App\Http\Controllers\Teacher\ClassroomController as TeacherClassroomController;
use App\Http\Controllers\Teacher\ClassroomPostController as TeacherClassroomPostController;
use App\Http\Controllers\Student\ClassroomController as StudentClassroomController;
use App\Http\Controllers\Student\ClassroomSubmissionController as StudentClassroomSubmissionController;
use App\Http\Controllers\TtsProxyController;
use Illuminate\Support\Facades\Route;

// Rute Utama: mengarahkan sesuai autentikasi dan peran
Route::get('/', function() {
    if (auth()->check()) {
        $user = auth()->user();
        if ($user->isAdmin()) {
            return redirect()->route('admin.dashboard');
        }
        if ($user->isTeacher()) {
            return redirect()->route('teacher.classroom.index');
        }
        return redirect()->route('student.classroom.index');
    }
    return redirect()->route('login');
})->name('home');

// --- Rute Test UI Baru ---
Route::get('/ui/login', function() { return view('auth.login'); });
Route::get('/ui/register', function() { return view('auth.register'); });
Route::get('/ui/student', function() { return redirect()->route('student.classroom.index'); });
Route::get('/ui/teacher', function() { return view('teacher.dashboard'); });
Route::get('/ui/kosakata/kategori', [\App\Http\Controllers\VocabularyController::class, 'categories'])->name('kosakata.categories');
Route::get('/ui/kosakata/kategori/{category}', [\App\Http\Controllers\VocabularyController::class, 'index'])->name('kosakata.category.show');
Route::get('/ui/kosakata', [\App\Http\Controllers\VocabularyController::class, 'index'])->name('kosakata.index');
Route::post('/ui/kosakata', [\App\Http\Controllers\VocabularyController::class, 'store'])->name('kosakata.store');
Route::put('/ui/kosakata/{vocabulary}', [\App\Http\Controllers\VocabularyController::class, 'update'])->name('kosakata.update');
Route::delete('/ui/kosakata/{vocabulary}', [\App\Http\Controllers\VocabularyController::class, 'destroy'])->name('kosakata.destroy');
Route::get('/ui/kosakata/show', function() { return view('student.kosakata.show'); });
Route::get('/ui/translator', function() { return view('student.translator.index'); });
Route::get('/ui/quiz', function() { return view('student.quiz.index'); });
Route::get('/ui/quiz/show', function() { return view('student.quiz.show'); });
Route::get('/ui/teacher/kelas', function() { return redirect()->route('teacher.classroom.index'); });
Route::get('/ui/student/kelas', function() { return redirect()->route('student.classroom.index'); });
Route::get('/api/tts', [TtsProxyController::class, 'speak'])->name('api.tts');
// -------------------------

// Rute Komentar, Kalender Pembelajaran, & Bookmark
Route::middleware('auth')->group(function () {
    Route::post('/classroom/posts/{post}/comments', [ClassroomCommentController::class, 'store'])->name('classroom.comment.store');
    Route::delete('/classroom/comments/{comment}', [ClassroomCommentController::class, 'destroy'])->name('classroom.comment.destroy');
    Route::get('/calendar', [\App\Http\Controllers\CalendarController::class, 'index'])->name('calendar.index');
    Route::get('/calendar/export-pdf', [\App\Http\Controllers\CalendarController::class, 'exportPdf'])->name('calendar.export_pdf');
    Route::get('/calendar/export-ics', [\App\Http\Controllers\CalendarController::class, 'exportIcs'])->name('calendar.export_ics');
    Route::post('/calendar/events', [\App\Http\Controllers\CalendarController::class, 'storeEvent'])->name('calendar.events.store');
    Route::put('/calendar/events/{event}', [\App\Http\Controllers\CalendarController::class, 'updateEvent'])->name('calendar.events.update');
    Route::delete('/calendar/events/{event}', [\App\Http\Controllers\CalendarController::class, 'destroyEvent'])->name('calendar.events.destroy');
    
    // Bookmark Materi
    Route::post('/student/bookmarks/toggle', [\App\Http\Controllers\Student\BookmarkController::class, 'toggle'])->name('student.bookmarks.toggle');
    Route::get('/student/bookmarks', [\App\Http\Controllers\Student\BookmarkController::class, 'index'])->name('student.bookmarks.index');
});

Route::get('/sekolah', [\App\Http\Controllers\Teacher\SekolahController::class, 'index'])->name('sekolah.index');
Route::get('/tampilsekolah', [\App\Http\Controllers\Teacher\SekolahController::class, 'tampil'])->name('sekolah.tampil');
Route::get('/sekolah', [\App\Http\Controllers\Teacher\SekolahController::class, 'index'])->name('sekolah.index');
Route::post('/sekolah', [\App\Http\Controllers\Teacher\SekolahController::class, 'store'])->name('sekolah.store');
Route::put('/sekolah/{sekolah}', [\App\Http\Controllers\Teacher\SekolahController::class, 'update'])->name('sekolah.update');
Route::delete('/sekolah/{sekolah}', [\App\Http\Controllers\Teacher\SekolahController::class, 'destroy'])->name('sekolah.destroy');



Route::get('/group', [\App\Http\Controllers\Student\GroupController::class, 'index'])->name('group.index');
Route::get('/tampilGroup', [\App\Http\Controllers\Student\GroupController::class, 'tampil'])->name('group.tampil');
Route::post('/group', [\App\Http\Controllers\Student\GroupController::class, 'store'])->name('group.store');
Route::put('/group/{group}', [\App\Http\Controllers\Student\GroupController::class, 'update'])->name('group.update');
Route::delete('/group/{group}', [\App\Http\Controllers\Student\GroupController::class, 'destroy'])->name('group.destroy');

// Rute Kelas untuk Pengajar (Teacher)
Route::middleware(['auth'])->prefix('teacher/classroom')->name('teacher.classroom.')->group(function () {
    Route::get('/', [TeacherClassroomController::class, 'index'])->name('index');
    Route::get('/create', [TeacherClassroomController::class, 'create'])->name('create');
    Route::post('/', [TeacherClassroomController::class, 'store'])->name('store');
    Route::get('/{classroom}', [TeacherClassroomController::class, 'show'])->name('show');
    Route::get('/{classroom}/edit', [TeacherClassroomController::class, 'edit'])->name('edit');
    Route::put('/{classroom}', [TeacherClassroomController::class, 'update'])->name('update');
    Route::delete('/{classroom}', [TeacherClassroomController::class, 'destroy'])->name('destroy');
    Route::post('/{classroom}/weeks/title', [TeacherClassroomController::class, 'updateWeekTitle'])->name('week.title.update');
    Route::post('/{classroom}/weeks/add', [TeacherClassroomController::class, 'addWeek'])->name('week.add');
    Route::delete('/{classroom}/weeks/{week}', [TeacherClassroomController::class, 'destroyWeek'])->name('week.destroy');
    Route::get('/{classroom}/members', [TeacherClassroomController::class, 'members'])->name('members');
    Route::delete('/{classroom}/members/{user}', [TeacherClassroomController::class, 'removeMember'])->name('member.remove');
    Route::post('/{classroom}/members', [TeacherClassroomController::class, 'addMember'])->name('member.add');
    Route::post('/submissions/{submission}/grade', [TeacherClassroomController::class, 'gradeSubmission'])->name('submission.grade');
    

    // Post & Assignments & Quiz Export / Preview
    Route::get('/{classroom}/posts/create', [TeacherClassroomPostController::class, 'create'])->name('post.create');
    Route::post('/{classroom}/posts', [TeacherClassroomPostController::class, 'store'])->name('post.store');
    Route::delete('/{classroom}/posts/{post}', [TeacherClassroomPostController::class, 'destroy'])->name('post.destroy');
    Route::post('/posts/{post}/toggle-visibility', [TeacherClassroomPostController::class, 'toggleVisibility'])->name('post.toggle_visibility');
    Route::get('/{classroom}/material/{post}', [TeacherClassroomController::class, 'showMaterial'])->name('material.show');
    Route::get('/quizzes/{quiz}/export-excel', [TeacherClassroomPostController::class, 'exportQuizAnswersExcel'])->name('quiz.export_excel');
    Route::get('/quizzes/{quiz}/preview', [TeacherClassroomPostController::class, 'previewQuizSubmissions'])->name('quiz.preview_submissions');
    Route::patch('/quizzes/{quiz}/toggle-review', [TeacherClassroomPostController::class, 'toggleQuizReview'])->name('quiz.toggle_review');
});

// Rute Bank Soal untuk Pengajar (Teacher & Admin)
Route::middleware(['auth'])->prefix('teacher/question-bank')->name('teacher.question-bank.')->group(function () {
    Route::get('/', [\App\Http\Controllers\Teacher\QuestionBankController::class, 'index'])->name('index');
    Route::get('/create', [\App\Http\Controllers\Teacher\QuestionBankController::class, 'create'])->name('create');
    Route::post('/', [\App\Http\Controllers\Teacher\QuestionBankController::class, 'store'])->name('store');
    Route::get('/api/list', [\App\Http\Controllers\Teacher\QuestionBankController::class, 'apiList'])->name('api.list');
    Route::get('/{question}/edit', [\App\Http\Controllers\Teacher\QuestionBankController::class, 'edit'])->name('edit');
    Route::put('/{question}', [\App\Http\Controllers\Teacher\QuestionBankController::class, 'update'])->name('update');
    Route::delete('/{question}', [\App\Http\Controllers\Teacher\QuestionBankController::class, 'destroy'])->name('destroy');
});

// Rute Kelas untuk Pelajar (Student)
Route::middleware(['auth'])->prefix('student/classroom')->name('student.classroom.')->group(function () {
    Route::get('/', [StudentClassroomController::class, 'index'])->name('index');
    Route::post('/join', [StudentClassroomController::class, 'join'])->name('join');
    Route::get('/{classroom}', [StudentClassroomController::class, 'show'])->name('show');
    Route::get('/{classroom}/material/{post}', [StudentClassroomController::class, 'showMaterial'])->name('material.show');

    // Submissions / Upload Tugas
    Route::get('/assignments/{assignment}', [StudentClassroomSubmissionController::class, 'show'])->name('submission.show');
    Route::post('/assignments/{assignment}', [StudentClassroomSubmissionController::class, 'store'])->name('submission.store');
    Route::delete('/assignments/{assignment}', [StudentClassroomSubmissionController::class, 'destroy'])->name('submission.destroy');

    // Evaluasi / Quiz Kelas
    Route::get('/quizzes/{quiz}', [\App\Http\Controllers\Student\ClassroomQuizController::class, 'show'])->name('quiz.show');
    Route::get('/quizzes/{quiz}/take', [\App\Http\Controllers\Student\ClassroomQuizController::class, 'take'])->name('quiz.take');
    Route::post('/quizzes/{quiz}', [\App\Http\Controllers\Student\ClassroomQuizController::class, 'submit'])->name('quiz.submit');
    Route::get('/quizzes/{quiz}/result/{attempt?}', [\App\Http\Controllers\Student\ClassroomQuizController::class, 'result'])->name('quiz.result');
    Route::get('/quizzes/{quiz}/review/{attempt?}', [\App\Http\Controllers\Student\ClassroomQuizController::class, 'review'])->name('quiz.review');
});

// Rute Tembang Macapat untuk Pengajar (Teacher)
Route::middleware(['auth'])->prefix('teacher/macapat')->name('teacher.macapat.')->group(function () {
    Route::get('/', [\App\Http\Controllers\Teacher\MacapatController::class, 'index'])->name('index');
    Route::get('/create', [\App\Http\Controllers\Teacher\MacapatController::class, 'create'])->name('create');
    Route::post('/', [\App\Http\Controllers\Teacher\MacapatController::class, 'store'])->name('store');
    Route::get('/{macapat}', [\App\Http\Controllers\Teacher\MacapatController::class, 'show'])->name('show');
    Route::get('/{macapat}/edit', [\App\Http\Controllers\Teacher\MacapatController::class, 'edit'])->name('edit');
    Route::put('/{macapat}', [\App\Http\Controllers\Teacher\MacapatController::class, 'update'])->name('update');
    Route::delete('/{macapat}', [\App\Http\Controllers\Teacher\MacapatController::class, 'destroy'])->name('destroy');
    Route::post('/{macapat}/details', [\App\Http\Controllers\Teacher\MacapatController::class, 'storeDetail'])->name('details.store');
    Route::delete('/details/{detail}', [\App\Http\Controllers\Teacher\MacapatController::class, 'destroyDetail'])->name('details.destroy');
});

// Kelola Aksara Jawa untuk Pengajar (Teacher CRUD)
Route::middleware(['auth'])->prefix('teacher/javanese-script')->name('teacher.javanese-script.')->group(function () {
    Route::get('/', [\App\Http\Controllers\Teacher\JavaneseScriptController::class, 'index'])->name('index');
    Route::get('/create', [\App\Http\Controllers\Teacher\JavaneseScriptController::class, 'create'])->name('create');
    Route::post('/', [\App\Http\Controllers\Teacher\JavaneseScriptController::class, 'store'])->name('store');
    Route::get('/{id}', [\App\Http\Controllers\Teacher\JavaneseScriptController::class, 'show'])->name('show');
    Route::get('/{id}/edit', [\App\Http\Controllers\Teacher\JavaneseScriptController::class, 'edit'])->name('edit');
    Route::put('/{id}', [\App\Http\Controllers\Teacher\JavaneseScriptController::class, 'update'])->name('update');
    Route::delete('/{id}', [\App\Http\Controllers\Teacher\JavaneseScriptController::class, 'destroy'])->name('destroy');
});

// Halaman Pembelajaran Tembang Macapat (Utama & Detail)
Route::get('/macapat', [\App\Http\Controllers\MacapatController::class, 'index'])->name('macapat.index');
Route::get('/macapat/{id}', [\App\Http\Controllers\MacapatController::class, 'show'])->name('macapat.show');

// Halaman Pembelajaran Aksara Jawa (Utama & Detail)
Route::get('/aksara-jawa', [\App\Http\Controllers\JavaneseScriptController::class, 'index'])->name('javanese-script.index');
Route::get('/aksara-jawa/{id}', [\App\Http\Controllers\JavaneseScriptController::class, 'show'])->name('javanese-script.show');

// Rute Pewayangan untuk Pengajar & Admin (Teacher CRUD)
Route::middleware(['auth'])->prefix('teacher/wayang')->name('teacher.wayang.')->group(function () {
    Route::get('/', [\App\Http\Controllers\Teacher\WayangController::class, 'index'])->name('index');
    Route::get('/create', [\App\Http\Controllers\Teacher\WayangController::class, 'create'])->name('create');
    Route::post('/', [\App\Http\Controllers\Teacher\WayangController::class, 'store'])->name('store');
    Route::get('/{character}', [\App\Http\Controllers\Teacher\WayangController::class, 'show'])->name('show');
    Route::get('/{character}/edit', [\App\Http\Controllers\Teacher\WayangController::class, 'edit'])->name('edit');
    Route::put('/{character}', [\App\Http\Controllers\Teacher\WayangController::class, 'update'])->name('update');
    Route::delete('/{character}', [\App\Http\Controllers\Teacher\WayangController::class, 'destroy'])->name('destroy');
});

// Halaman Pembelajaran Pewayangan (Katalog Publik/Siswa)
Route::get('/wayang', [\App\Http\Controllers\WayangController::class, 'index'])->name('wayang.index');

// Rute CRUD Pewayangan (Dikelola oleh Teacher\WayangController)
Route::middleware(['auth'])->prefix('wayang')->name('wayang.')->group(function () {
    Route::get('/create', [\App\Http\Controllers\Teacher\WayangController::class, 'create'])->name('create');
    Route::post('/', [\App\Http\Controllers\Teacher\WayangController::class, 'store'])->name('store');
    Route::get('/{character}/edit', [\App\Http\Controllers\Teacher\WayangController::class, 'edit'])->name('edit');
    Route::put('/{character}', [\App\Http\Controllers\Teacher\WayangController::class, 'update'])->name('update');
    Route::delete('/{character}', [\App\Http\Controllers\Teacher\WayangController::class, 'destroy'])->name('destroy');
});

// Detail Tokoh Wayang (Evaluasi setelah /create)
Route::get('/wayang/{character}', [\App\Http\Controllers\WayangController::class, 'show'])->name('wayang.show');

// Rute Kawruh Basa untuk Pengajar & Admin (Teacher CRUD)
Route::middleware(['auth'])->prefix('teacher/kawruh-basa')->name('teacher.kawruh-basa.')->group(function () {
    Route::get('/', [\App\Http\Controllers\Teacher\KawruhBasaController::class, 'index'])->name('index');
    Route::post('/', [\App\Http\Controllers\Teacher\KawruhBasaController::class, 'store'])->name('store');
    Route::put('/{category}/{id}', [\App\Http\Controllers\Teacher\KawruhBasaController::class, 'update'])->name('update');
    Route::delete('/{category}/{id}', [\App\Http\Controllers\Teacher\KawruhBasaController::class, 'destroy'])->name('destroy');
});

// Halaman Pembelajaran Kawruh Basa Jawa (Katalog Siswa/Publik)
Route::get('/kawruh-basa', [\App\Http\Controllers\KawruhBasaController::class, 'index'])->name('kawruh-basa.index');

Route::post('/translate', CustomerTranslateController::class)->name('customer.translate');
Route::post('/quiz/attempt', CustomerQuizAttemptController::class)->name('customer.quiz.attempt');

// Optional: keep Laravel welcome page accessible.
Route::view('/welcome', 'welcome')->name('welcome');

Route::get('/dashboard', function () {
    return redirect('/ui/student');
})->middleware(['auth'])->name('dashboard');

Route::middleware('auth')->group(function () {
    Route::get('/profile', [ProfileController::class, 'edit'])->name('profile.edit');
    Route::patch('/profile', [ProfileController::class, 'update'])->name('profile.update');
    Route::delete('/profile', [ProfileController::class, 'destroy'])->name('profile.destroy');
});

Route::middleware(['auth'])->prefix('admin')->name('admin.')->group(function () {
    Route::get('/', [\App\Http\Controllers\Admin\DashboardController::class, 'index'])->name('dashboard');
    Route::get('/dashboard', [\App\Http\Controllers\Admin\DashboardController::class, 'index'])->name('dashboard.index');
    Route::get('/calendar', [\App\Http\Controllers\CalendarController::class, 'index'])->name('calendar');

    // Manajemen Akun Pengajar (Teachers)
    Route::get('/users/teachers', [\App\Http\Controllers\Admin\UserController::class, 'indexTeachers'])->name('users.teachers.index');
    Route::get('/users/teachers/create', [\App\Http\Controllers\Admin\UserController::class, 'createTeacher'])->name('users.teachers.create');
    Route::post('/users/teachers', [\App\Http\Controllers\Admin\UserController::class, 'storeTeacher'])->name('users.teachers.store');
    Route::get('/users/teachers/{user}/edit', [\App\Http\Controllers\Admin\UserController::class, 'editTeacher'])->name('users.teachers.edit');
    Route::put('/users/teachers/{user}', [\App\Http\Controllers\Admin\UserController::class, 'updateTeacher'])->name('users.teachers.update');
    Route::delete('/users/teachers/{user}', [\App\Http\Controllers\Admin\UserController::class, 'destroyTeacher'])->name('users.teachers.destroy');

    // Manajemen Akun Pelajar (Students)
    Route::get('/users/students', [\App\Http\Controllers\Admin\UserController::class, 'indexStudents'])->name('users.students.index');
    Route::get('/users/students/create', [\App\Http\Controllers\Admin\UserController::class, 'createStudent'])->name('users.students.create');
    Route::post('/users/students', [\App\Http\Controllers\Admin\UserController::class, 'storeStudent'])->name('users.students.store');
    Route::get('/users/students/{user}/edit', [\App\Http\Controllers\Admin\UserController::class, 'editStudent'])->name('users.students.edit');
    Route::put('/users/students/{user}', [\App\Http\Controllers\Admin\UserController::class, 'updateStudent'])->name('users.students.update');
    Route::delete('/users/students/{user}', [\App\Http\Controllers\Admin\UserController::class, 'destroyStudent'])->name('users.students.destroy');

    // Toggle Status Akun (Aktif / Nonaktif)
    Route::patch('/users/{user}/toggle-status', [\App\Http\Controllers\Admin\UserController::class, 'toggleStatus'])->name('users.toggle_status');

    // Log Aktivitas Interaksi Pembelajaran
    Route::get('/activities', [\App\Http\Controllers\Admin\ActivityLogController::class, 'index'])->name('activities.index');
    Route::post('/activities/reset', [\App\Http\Controllers\Admin\ActivityLogController::class, 'reset'])->name('activities.reset');
    Route::post('/activities/restore', [\App\Http\Controllers\Admin\ActivityLogController::class, 'restore'])->name('activities.restore');

});

// Download attachment dengan nama asli file
Route::get('/attachments/{attachment}/download', function (\App\Models\ClassroomPostAttachment $attachment) {
    $path = storage_path('app/public/' . $attachment->file_path);
    if (!file_exists($path)) {
        abort(404, 'File tidak ditemukan.');
    }
    return response()->download($path, $attachment->original_name);
})->name('attachment.download');

require __DIR__ . '/auth.php';
