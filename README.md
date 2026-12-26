# SB3 to PS3 PKG Converter

Herramienta experimental para analizar proyectos Scratch 3 (.sb3) y preparar su futura adaptación a PlayStation 3 con HEN.

## Estado actual

- [x] Interfaz web en español.
- [x] Importación de archivos .sb3 en el navegador.
- [x] Lectura de project.json y listado de recursos del ZIP.
- [x] Conteo de bloques y generación de informe JSON.
- [ ] Runtime Scratch compatible con PS3.
- [ ] Traducción/interpretación de bloques.
- [ ] Renderizado de sprites, disfraces, escenarios y audio en PS3.
- [ ] Compilación y empaquetado PKG probado en hardware real.

**Importante:** la versión actual es un analizador, no un conversor terminado. No genera un PKG ni promete compatibilidad completa. Un archivo PKG solo será válido cuando exista un runtime PS3 compilado y empaquetado correctamente.

## Usar la web

Abrí `index.html` desde un servidor estático (por ejemplo GitHub Pages) y cargá un archivo `.sb3`. También podés ejecutar un servidor local desde la carpeta:

```bash
python -m http.server 8000
```

Luego abrí `http://localhost:8000`.

## Próximas etapas

1. Definir el subconjunto de bloques Scratch soportado.
2. Implementar el runtime nativo y controles de DualShock 3.
3. Incorporar sprites, disfraces, fondos, audio y bucle de eventos.
4. Compilar con un toolchain PS3 compatible.
5. Generar un PKG de prueba y verificar instalación/ejecución en PS3 HEN.

## Requisitos para desarrollo PS3

Se necesita un entorno de desarrollo compatible con PS3 (por ejemplo PSL1GHT o PS3SDK, según el runtime elegido), además de las herramientas de empaquetado correspondientes. La compilación no se puede hacer desde GitHub Pages ni desde el navegador.

## Licencia

MIT. Scratch es una marca de sus respectivos titulares; este proyecto no está afiliado a Scratch ni a Sony.