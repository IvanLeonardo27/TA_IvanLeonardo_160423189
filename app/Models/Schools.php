<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Schools extends Model
{
    //
    protected $table = 'schools';

    public $timestamps = false;

    protected $fillable = [
        'school_name',
        'school_address',
    ];
}
