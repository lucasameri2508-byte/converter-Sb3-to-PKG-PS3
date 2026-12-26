# Runtime PS3 y generación de PKG

## Pipeline implementado

El Makefile usa las reglas ppu_rules de PSL1GHT para construir el ELF/SELF y ejecutar make pkg. Esas reglas preparan PARAM.SFO, EBOOT.BIN y el contenedor PKG con las herramientas instaladas por el toolchain. Documentación: https://github.com/ps3dev/PSL1GHT

## Estado actual

source/main.c es un ejecutable mínimo de prueba para comprobar la cadena de compilación y empaquetado. No muestra una interfaz ni ejecuta proyectos Scratch. El PKG de esta etapa solo sirve para validar que el entorno de compilación puede producir un paquete.

Todavía falta implementar inicio/cierre desde XMB, renderizado 2D, carga del proyecto y recursos, sprites, audio, eventos, bloques Scratch y entrada del DualShock 3.

## Compilar

Con PSL1GHT y PS3DEV instalados y configurados:

```sh
python3 builder/build.py
```

También se puede ejecutar:

```sh
make -C runtime/ps3 pkg
```

El resultado se copia a dist/SB3-PS3-Runtime.pkg. GitHub Pages no puede compilar aplicaciones PS3.
