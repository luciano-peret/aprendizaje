# Notas de Git

- git status: muestra en qué rama estoy y si hay cambios sin guardar
- git add: elegir qué entra en el próximo commit
- git commit -m "...": guardar una foto en el historial con un mensaje
- git push: subir los commits a GitHub
- git log --oneline: ver el historial
- .gitignore: evitar que se suban basura y secretos

Esas letras con guion se llaman opciones (o flags). Le cambian el comportamiento a un comando. En vez de hacer lo que hace siempre, el comando hace una variante.

------------------------------------------------------------------------------------------------

EXPLICACION DE LETRAS CON(-) ANTES DE UN COMANDO

Los que viste:

git switch -c agrego-progreso
git switch solo: te pasa a una rama que ya existe.
Con -c (de create): crea la rama y te pasa a ella.
open -e PROGRESO.md
open solo: abre el archivo con el programa que la Mac tenga por defecto para ese tipo de archivo. Puede ser VS Code o cualquier otro.
Con -e (de editor): lo abre siempre en TextEdit.
git commit -m "..."
Con -m (de message): ponés el mensaje del commit ahí mismo. Sin -m, Git abre un editor en la Terminal para que lo escribas, y para alguien que recién empieza eso es incómodo.
git log --oneline
Es lo mismo, pero con nombre largo y dos guiones. Muestra cada commit en una sola línea.

Regla general:

Un guion va con una letra (-c).
Dos guiones van con una palabra (--oneline).
Muchas veces son la misma opción escrita de dos formas, por ejemplo -m y --message.

Tip: para ver qué opciones tiene un comando de Git, escribí git switch -h (por ejemplo) y apretá Enter. Te muestra un resumen.

-----------------------------------------------------------------------------------------------

 COMANDOS PARA CREAR UNA RAMA Y UN PR

- git switch -c nombre: crear una rama y pasarte a ella
- git switch main: volver a main
- git branch: ver las ramas (-a muestra también las de GitHub)
- git push -u origin nombre: subir una rama nueva
- Pull request: abrirlo, revisar en Files changed y mergear
- git pull: traer a tu Mac los cambios de GitHub
- git branch -d y git fetch --prune: limpiar ramas viejas

- Qué son las opciones con guion (-c, -m, --oneline)

El flujo de trabajo es siempre el mismo: rama → commit → push → PR → revisión → merge → pull → limpiar. Así se trabaja en cualquier equipo de automatización.
-----------------------------------------------------------------------------------------------