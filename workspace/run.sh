#!/usr/bin/env bash
# Usage: ./run.sh a              -> runs a.cpp or a.py (whichever exists) with a.in (or keyboard input if a.in is missing)
#        ./run.sh a.cpp | a.py   -> same, but picks the language explicitly (needed if both a.cpp and a.py exist)
#        ./run.sh a new cpp      -> creates a.cpp from template.cpp (cpp is the default, so "./run.sh a new" works too)
#        ./run.sh a new py       -> creates a.py from template.py
set -e
arg="$1"
if [ -z "$arg" ]; then echo "Usage: ./run.sh <problem>[.cpp|.py] [new [cpp|py]]"; exit 1; fi

# Split an optional extension off the problem name.
case "$arg" in
    *.cpp) name="${arg%.cpp}"; lang="cpp" ;;
    *.py)  name="${arg%.py}";  lang="py" ;;
    *)     name="$arg";        lang="" ;;
esac

if [ "$2" = "new" ]; then
    lang="${3:-${lang:-cpp}}"
    if [ "$lang" != "cpp" ] && [ "$lang" != "py" ]; then echo "Unknown language: $lang (use cpp or py)"; exit 1; fi
    if [ -e "$name.$lang" ]; then echo "$name.$lang already exists"; exit 1; fi
    cp "template.$lang" "$name.$lang"
    touch "$name.in"
    echo "Created $name.$lang and $name.in"
    exit 0
fi

# No extension given: use whichever source file exists.
if [ -z "$lang" ]; then
    if [ -e "$name.cpp" ] && [ -e "$name.py" ]; then
        echo "Both $name.cpp and $name.py exist; run ./run.sh $name.cpp or ./run.sh $name.py"; exit 1
    elif [ -e "$name.cpp" ]; then lang="cpp"
    elif [ -e "$name.py" ]; then lang="py"
    else echo "Neither $name.cpp nor $name.py exists"; exit 1
    fi
fi

if [ "$lang" = "cpp" ]; then
    # WinLibs is installed under a path with spaces ("Usuario Invitado"), which breaks the linker.
    # Using the 8.3 short path plus -B for the lib folder avoids it.
    MINGW='C:\Users\USUARI~1\AppData\Local\MICROS~1\WinGet\Packages\BRECHT~1.SOU\mingw64'
    "$MINGW\\bin\\g++.exe" -B "$MINGW\\x86_64-w64-mingw32\\lib\\" \
        -std=c++17 -O2 -Wall -Wextra -Wshadow -DLOCAL -o "$name.exe" "$name.cpp"
    cmd=(./"$name.exe")
else
    # Override with e.g. PYTHON=pypy3 ./run.sh a
    cmd=("${PYTHON:-python}" "$name.py")
fi

if [ -s "$name.in" ]; then
    "${cmd[@]}" < "$name.in"
else
    "${cmd[@]}"
fi
