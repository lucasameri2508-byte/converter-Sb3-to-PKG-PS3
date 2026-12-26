#!/usr/bin/env python3
"""Build a PS3 PKG from the native runtime using an installed PSL1GHT toolchain."""
import argparse, os, re, shutil, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
RUNTIME=ROOT/'runtime'/'ps3'
def main():
 p=argparse.ArgumentParser(description='Compile and package the native PS3 runtime.')
 p.add_argument('--title',default='SB3 PS3 Runtime')
 p.add_argument('--appid',default='LUCX00001',help='Nine-character PS3 application ID')
 p.add_argument('--content-id',default=None)
 p.add_argument('--output',default=str(ROOT/'dist'/'SB3-PS3-Runtime.pkg'))
 p.add_argument('--clean',action='store_true')
 a=p.parse_args()
 if not os.environ.get('PSL1GHT'): sys.exit('ERROR: PSL1GHT no está definido.')
 if not os.environ.get('PS3DEV'): sys.exit('ERROR: PS3DEV no está definido.')
 if not re.fullmatch(r'[A-Z0-9]{9}',a.appid): sys.exit('ERROR: APPID debe tener exactamente 9 caracteres A-Z/0-9.')
 cid=a.content_id or f'UP0001-{a.appid}_00-0000000000000000'
 if len(cid)!=36: sys.exit('ERROR: CONTENTID debe tener 36 caracteres.')
 make=shutil.which('make')
 if not make: sys.exit('ERROR: no se encontró make.')
 env=os.environ.copy(); env.update({'TITLE':a.title,'APPID':a.appid,'CONTENTID':cid})
 if a.clean: subprocess.run([make,'clean'],cwd=RUNTIME,env=env,check=True)
 print('Compilando ELF/SELF y generando PKG con PSL1GHT…')
 subprocess.run([make,'pkg'],cwd=RUNTIME,env=env,check=True)
 built=RUNTIME/'SB3PS3Runtime.pkg'
 if not built.is_file() or built.stat().st_size==0: sys.exit('ERROR: PSL1GHT no produjo el PKG esperado.')
 output=Path(a.output).resolve(); output.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(built,output)
 print(f'PKG generado: {output} ({output.stat().st_size} bytes)')
 print('ATENCIÓN: contiene un ejecutable mínimo de prueba; todavía no ejecuta proyectos SB3.')
if __name__=='__main__': main()
