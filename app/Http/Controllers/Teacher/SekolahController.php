<?php

namespace App\Http\Controllers\Teacher;

use App\Http\Controllers\Controller;
use App\Models\Schools;
use Illuminate\Support\Facades\Gate;
use Illuminate\Support\Facades\Auth;
use Illuminate\Support\Facades\DB; 
use Illuminate\Http\Request;

class SekolahController extends Controller
{
    /**
     * Display a listing of the resource.
     */
    public function index()
    {
        //
        Gate::authorize('teacher');

        $schools = Schools::orderBy('id', 'desc')->get();

        return view('teacher.sekolah.index', compact('schools'));

    }
    public function tampil()
    {
        //
        Gate::authorize('teacher');

        $teacher = DB::table('school_teachers')
            ->join('schools', 'school_teachers.id_school', '=', 'schools.id')
            ->join('users', 'school_teachers.id_teacher', '=', 'users.id')
            ->leftJoin('teacher_profiles', 'users.id', '=', 'teacher_profiles.user_id')
            ->select(
                'schools.school_name',
                'schools.school_address',
                'users.name as teacher_name',
                DB::raw('(SELECT COUNT(*) FROM classrooms where classrooms.teacher_id = users.id AND classrooms.deleted_at IS NULL) as total_classrooms')
            )
            ->get();

        return view('teacher.sekolah.tampil', compact('teacher'));

    }

    /**
     * Show the form for creating a new resource.
     */
    public function create()
    {
        //
    }

    /**
     * Store a newly created resource in storage.
     */
    public function store(Request $request)
    {
        //
        $request->validate([
            'school_name' => 'required|string|max:255',
            'school_address' => 'required|string|max:255'
        ]);

        Schools::create([
            'school_name' => $request->school_name,
            'school_address' => $request->school_address
        ]);

        return redirect()->route('sekolah.index')->with('success', 'Sekolah berhasil ditambahkan.');
    }

    /**
     * Display the specified resource.
     */
    public function show(string $id)
    {
        //
    }

    /**
     * Show the form for editing the specified resource.
     */
    public function edit(string $id)
    {
        //
    }

    /**
     * Update the specified resource in storage.
     */
    public function update(Request $request, string $id)
    {
        //
    }

    /**
     * Remove the specified resource from storage.
     */
    public function destroy(string $id)
    {
        //
    }
}
