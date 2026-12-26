#!/usr/bin/env python3
"""Empaquetador experimental. No compila el runtime ni convierte bloques SB3."""
import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description="Empaquetar un ELF PS3 ya compilado.")
    parser.add_argument("--elf", required=True, help="Ruta al EBOOT.ELF/ELF compilado para PS3")
    parser.add_argument("--content-id", default="UP0001-LUCX00001_00-SB3TOPS3CONV0001")
    parser.add_argument("--output", default="dist/SB3-PS3-Converter.pkg")
    args = parser.parse_args()

    elf = Path(args.elf).resolve()
    if not elf.is_file():
        sys.exit(f"ERROR: no existe el ELF: {elf}")
    tool = shutil.which("make_package_npdrm")
    if not tool:
        sys.exit("ERROR: no se encontró make_package_npdrm. Instalá/configurá un toolchain PS3 compatible; no se generó ningún PKG.")
    if len(args.content_id) != 36:
        sys.exit("ERROR: el Content ID debe tener 36 caracteres.")
    out = Path(args.output).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = [tool, "--contentid", args.content_id, str(elf), str(out)]
    print("Ejecutando:", " ".join(cmd))
    result = subprocess.run(cmd, check=False)
    if result.returncode:
        sys.exit(result.returncode)
    if not out.is_file() or out.stat().st_size == 0:
        sys.exit("ERROR: la herramienta no produjo un PKG verificable.")
    print(f"PKG creado: {out} ({out.stat().st_size} bytes)")
    print("Aviso: este script solo empaqueta un ELF existente; no convierte SB3.")
if __name__ == "__main__":
    main()
