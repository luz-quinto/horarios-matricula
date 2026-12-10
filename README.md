# Cruces de horarios · Sistema de matrículas
Avance académico en Python 3 para comparar dos bloques del mismo día que usan el mismo recurso (docente o aula). El extremo final queda libre. Los datos de demostración son casos de prueba, sin registros de estudiantes.

## Ejecutar desde la carpeta del proyecto
```sh
python horarios.py 08:00 10:00 09:00 11:00
python horarios.py 08:00 10:00 10:00 11:00
python -m unittest -v
```
Resultados esperados: Hay cruce / Sin cruce. En Windows también puedes usar py en lugar de python.
Ejemplo en Windows: `py horarios.py 08:00 10:00 09:00 11:00` muestra "Hay cruce".

## Alcance
Detecta bloques idénticos y admite bloques separados.

## Práctica en equipo
1. Con Git y GitHub CLI autenticado, abre esta carpeta, ejecuta `git init -b main`, `git add .`, `git commit -m "Agregar validador y pruebas"` y `gh repo create ORGANIZACION/horarios-matricula --public --source=. --remote=origin --push`. Sustituye ORGANIZACION por la organización real. En Settings → Collaborators and teams, invita a los tres usuarios con rol Write. Cada persona debe aceptar.
2. Cada integrante clona el repositorio con su propia cuenta. Antes de fusionar cambios, los tres parten del mismo commit en main y ejecutan `git switch -c feature/NOMBRE`. Usar nombres distintos: bloques-identicos, bloques-separados y uso-windows.
3. La primera persona agrega una prueba para dos bloques idénticos y cambia la línea «Validación de intervalos horarios.» por «Detecta bloques idénticos.». La segunda agrega una prueba de bloques separados y reemplaza esa misma línea por «Admite bloques separados.». Agregar los métodos en lugares diferentes del archivo de pruebas. La tercera amplía el ejemplo de uso en Windows en otra sección.
4. Cada autor ejecuta las pruebas, registra el cambio con git add y git commit, sube su rama con `git push -u origin HEAD` y abre un PR hacia main. Revisar en círculo: el segundo revisa al primero, el tercero al segundo y el primero al tercero. Cada revisor comprueba el resultado, comenta una decisión concreta y registra su revisión en Files changed → Review changes.
5. Fusionar primero bloques-identicos. En la rama bloques-separados ejecutar `git fetch origin` y `git merge origin/main`. Abrir README.md, sustituir el bloque marcado por «Detecta bloques idénticos y admite bloques separados.», eliminar los marcadores, revisar git status y resolver cualquier otro archivo conservando las dos pruebas. Ejecutar pruebas, git add, git commit y git push. Solicitar revisión de la resolución y fusionar los PR restantes cuando pasen los controles.
6. Desde main actualizado: `git switch main`, `git pull --ff-only`, `git tag -a v0.1.0 -m "Primera entrega del validador"`, `git push origin v0.1.0`. Actions vuelve a probar la etiqueta y publica el release con horarios.py. Verificar el archivo en Releases. Si falla, abrir el registro de Actions y revisar permisos de escritura de contenidos de la organización.

## Evidencias para la evaluación
Registrar la URL pública, acceso Write de los tres integrantes, enlaces de los tres PR con autores y revisores distintos, commit de resolución y enlace del release v0.1.0. Estas evidencias corresponden a las cuentas reales del equipo. 
