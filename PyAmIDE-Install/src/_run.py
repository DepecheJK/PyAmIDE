# Runs a program from PyAmIDE: sys.path of the script and error record for the IDE and the AI chat (compiled to .mpy).
# argv: _run.py lib_drawer script [-c check syntax | -d debugger]
import sys

_p = sys.argv[2]
_m = sys.argv[3] if len(sys.argv) > 3 else ""
_i = max(_p.rfind("/"), _p.rfind(":"))
if _i >= 0 and _p[_i] == "/":
    sys.path.insert(0, _p[:_i])
else:
    # bare file name or "disk:file": MicroPython appends "/", and "disk:/x" in AmigaDOS is the
    # parent drawer, so change to the drawer and search relative to it
    if _i >= 0:
        import os

        os.chdir(_p[: _i + 1])
    sys.path.insert(0, "")
sys.argv[:] = [_p]
if _m and _m not in ("-c", "-d"):
    sys.argv.append(_m)  # PyAmIDE tools get the file from the editor
try:
    open("T:pyamide.err", "w").close()
except OSError:
    pass


def _save(e):
    with open("T:pyamide.err", "w") as f:
        sys.print_exception(e, f)


try:
    with open(_p) as _f:
        _s = _f.read()
    _c = compile(_s, _p, "exec")
except SyntaxError as _e:
    # no printing: the output window does not open, the IDE jumps to the faulty line
    _save(_e)
    sys.exit(10)
if _m == "-c":
    sys.exit(0)
try:
    if _m == "-d":
        import _dbg

        _dbg.run(_p, _s)
    else:
        exec(_c, {"__name__": "__main__"})
except SystemExit:
    raise
except BaseException as _e:
    if _m == "-d":
        import _dbg

        _dbg.save_error(_e, _p)
    else:
        _save(_e)
        try:
            import _dbg

            with open("T:pyamide.err") as _f:
                _dbg._report(_f.read())
        except ImportError:
            sys.print_exception(_e)
    sys.exit(10)
