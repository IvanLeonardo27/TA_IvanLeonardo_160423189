<?php

namespace App\Http\Controllers\Student;

use App\Http\Controllers\Controller;
use Illuminate\Http\Request;
use App\Models\Group;
use Illuminate\Support\Facades\Gate;
use Illuminate\Support\Facades\DB;

class GroupController extends Controller
{
    public function index()
    {
        Gate::authorize('student');

        $class_groups = Group::with('student')->orderBy('id', 'desc')->get();

        $students = DB::table('users')
            ->join('student_profiles', 'users.id', '=', 'student_profiles.user_id')
            ->select(
                'users.id as id',
                'users.name as student_name',
            )
            ->orderBy('users.name', 'asc')
            ->get();

        return view('student.group.index', compact('class_groups', 'students'));
    }

    public function store(Request $request)
    {
        // Validasi input
        $request->validate([
            'student_id' => 'required|integer|exists:users,id',
            'roles' => 'required|string|max:255'
        ]);

        // Simpan ke tabel class_groups
        Group::create([
            'student_id' => $request->student_id,
            'roles' => $request->roles
        ]);

        return redirect()->route('group.index')->with('success', 'Group berhasil ditambahkan.');
    }
}