"""Rechenjobs schonend laufen lassen, während der Nutzer spielt (CS).
Aufruf im Skript: `import drossel; drossel.an(maske=0xF00)` – setzt Leerlauf-Priorität und bindet an die
Kerne der Maske (Standard: Kerne 8–11 von 12). Gibt die tatsächlich gesetzten Werte zurück.
Hintergrund: ctypes reicht GetCurrentProcess() ohne restype als 32-Bit-int weiter → Handle kaputt,
SetPriorityClass wirkt still nicht. Deshalb hier mit expliziten Typen und Gegenprobe."""
import ctypes
import os
import sys

IDLE = 0x40


def an(maske=0xF00, threads=None):
    if os.environ.get("VOLLGAS") == "1":  # Nutzer erlaubt volle Leistung: keine Drossel
        print("[drossel] VOLLGAS – alle Kerne, normale Priorität", flush=True)
        return None
    if threads:
        for v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
            os.environ[v] = str(threads)
    if sys.platform != "win32":
        os.nice(19)
        return None
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.GetCurrentProcess.restype = ctypes.c_void_p
    k.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
    k.GetPriorityClass.argtypes = [ctypes.c_void_p]
    k.GetPriorityClass.restype = ctypes.c_uint32
    k.SetProcessAffinityMask.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
    h = k.GetCurrentProcess()
    k.SetPriorityClass(h, IDLE)
    if maske:
        k.SetProcessAffinityMask(h, maske)
    prio = k.GetPriorityClass(h)
    print(f"[drossel] Priorität {'Leerlauf' if prio == IDLE else hex(prio)}, Kerne {hex(maske or 0)}", flush=True)
    return prio
