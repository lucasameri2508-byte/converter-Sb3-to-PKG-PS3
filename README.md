# SB3 to PS3 PKG Converter

Herramienta experimental para analizar proyectos Scratch 3 (.sb3) y preparar su adaptación a PlayStation 3 con HEN.

## Qué funciona

- [x] Interfaz web en español.
- [x] Importación y análisis básico de archivos .sb3.
- [x] Lectura de project.json, objetos, bloques y recursos.
- [x] Exportación de informe JSON.
- [x] Makefile PSL1GHT para compilar y empaquetar una aplicación PS3.
- [x] Script de compilación que valida el entorno y copia el PKG generado.
- [ ] Runtime Scratch: sprites, disfraces, escenarios, audio y eventos.
- [ ] Intérprete/traductor de bloques.
- [ ] Compatibilidad validada con proyectos SB3 reales.

**Importante:** el PKG de prueba actual contiene un ejecutable nativo mínimo. Sirve para comprobar la cadena ELF/SELF/PKG, pero todavía no ejecuta proyectos Scratch. No es un conversor terminado.

## Analizar un SB3

Abrí index.html desde GitHub Pages o un servidor estático. Para servirlo localmente: python -m http.server 8000 y abrí http://localhost:8000.

## Generar el PKG de prueba

Se necesita un entorno PSL1GHT/PS3DEV correctamente instalado. PSL1GHT es un SDK homebrew de código abierto; su documentación explica que el toolchain proporciona compiladores PPU/SPU y herramientas de empaquetado: https://github.com/ps3dev/PSL1GHT

Con PSL1GHT y PS3DEV configurados:

```sh
python3 builder/build.py
```

El resultado esperado es dist/SB3-PS3-Runtime.pkg. También se puede ejecutar make -C runtime/ps3 pkg.

## Próximas etapas

1. Crear una aplicación PS3 visible y con cierre correcto desde XMB.
2. Implementar renderizado 2D y carga de recursos.
3. Interpretar un subconjunto inicial de bloques Scratch.
4. Añadir compatibilidad por etapas y reportar claramente los bloques no soportados.
5. Probar cada PKG antes de declarar soporte.

## Licencia

MIT. Scratch es una marca de sus respectivos titulares; este proyecto no está afiliado a Scratch ni a Sony.
