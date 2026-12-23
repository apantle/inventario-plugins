# Plugins del visor de inventario

El plugin [`js/alpha.js`](js/alpha.js) es una prueba del perfil `alpha` para la PR 3 del visor:

- La ubicación `ACLARACIONES` no muestra la alerta de mezcla de **almacenes**. La alerta de mezcla de **cuentas** y los datos originales permanecen intactos. El filtro de mezcla de almacenes tampoco selecciona esa ubicación.
- Añade el modo «Termina con» a la coincidencia de ubicación. Se aplica a cada término separado por coma, punto y coma o salto de línea y respeta los demás filtros.

La opción depende del hook `locationMatchModes` añadido a la PR 3; con una versión anterior del visor solo funciona la excepción de alerta. Con el perfil base no se carga el plugin. Si el modo guardado deja de estar disponible, el visor vuelve a «Contiene».

El visor carga el script desde `https://apantle.github.io/inventario-plugins/js/alpha.js`. El plugin corre con permisos de la página: debe mantenerse bajo control de responsables de confianza y no constituye un control de acceso. Este repositorio y GitHub Pages son públicos; no subir datos reales ni secretos.

## Prueba del plugin

```sh
python -m pip install -r requirements-test.txt
python tests-alpha.py
```

Las pruebas validan las dos reglas con QuickJS; el comportamiento integrado también debe comprobarse en navegador con el visor.
