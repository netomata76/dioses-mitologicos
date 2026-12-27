# Dioses Mitológicos — 15 dioses jefes para Minecraft Java 1.20.1 (Forge 47.2.0)

Dioses de mitologías de todo el mundo como jefes: griega, nórdica, egipcia,
mexica, japonesa e hindú. Cada dios tiene barra de jefe, su propio templo/dungeon,
un ataque especial según su deidad y un arma legendaria que suelta al morir
(y que tú puedes usar con clic derecho).

## Cómo invocarlos

- **Tótem** (pestaña creativa "Dioses Mitológicos"): usa el tótem del dios
  sobre el suelo. Se construye su **templo/dungeon frente a ti** (15x15, con
  pilares, altar y un cofre con tesoro) y el dios aparece adentro.
  **¡Ojo!** El templo reemplaza los bloques del área: úsalo en un lugar plano
  y abierto, lejos de tu casa.
- **Huevo de aparición**: invoca solo al dios, sin templo.
- **Comando** (con trucos activados): `/summon diosesmitologicos:<id>`.

## Los 15 dioses

| Dios | Mitología | Vida | Daño | Ataque especial | Arma que suelta |
|---|---|---|---|---|---|
| Zeus | Griega | 450 | 18 | Invoca 3 rayos sobre ti | Rayo de Zeus |
| Poseidón | Griega | 430 | 17 | Invoca ahogados que pelean por él | Tridente de Poseidón |
| Hades | Griega | 460 | 18 | Te drena la vida y se cura con ella | Horca de Hades |
| Odín | Nórdica | 440 | 17 | Lanza 3 jabalinas contra ti | Gungnir, lanza de Odín |
| Thor | Nórdica | 470 | 20 | Onda de choque con rayos si te acercas | Mjolnir, martillo de Thor |
| Loki | Nórdica | 380 | 15 | Se teletransporta detrás de ti y te ciega | Daga de Loki |
| Ra | Egipcia | 430 | 16 | Dispara bolas de fuego del sol | Báculo de Ra |
| Anubis | Egipcia | 420 | 16 | Invoca momias (husks) y roba vida al golpear | Guadaña de Anubis |
| Quetzalcóatl | Mexica | 440 | 16 | Viento que te levanta y te empuja | Pluma de Quetzalcóatl |
| Tláloc | Mexica | 450 | 17 | Lluvia de rayos alrededor de ti | Máscara de Tláloc |
| Amaterasu | Japonesa | 410 | 15 | Destello solar que ciega y quema | Espejo de Amaterasu |
| Susanoo | Japonesa | 440 | 18 | Se lanza contra ti con un rayo | Katana de Susanoo |
| Atenea | Griega | 430 | 17 | Escudo de la Égida: se vuelve casi invulnerable por unos segundos | Lanza de Atenea |
| Shiva | Hindú | 480 | 19 | Rayo del tercer ojo que quema y empuja | Tridente de Shiva |
| Huitzilopochtli | Mexica | 460 | 19 | Invoca guerreros del sol (esqueletos) | Macuahuitl de Huitzilopochtli |

Todas las armas pegan fuerte cuerpo a cuerpo y tienen poder con clic derecho:
rayos (Zeus y Thor), ola (Poseidón), invisibilidad (Hades), jabalina (Odín),
teletransporte (Loki), bola de fuego (Ra), Wither en área (Anubis), vuelo con
caída lenta (Quetzalcóatl), tormenta (Tláloc), ceguera y fuego (Amaterasu) y
embestida (Susanoo), escudo de la Égida (Atenea), rayo de fuego del tercer ojo (Shiva) y ola de fuego (Huitzilopochtli).

## Todos los comandos de invocación

```
/summon diosesmitologicos:zeus
/summon diosesmitologicos:poseidon
/summon diosesmitologicos:hades
/summon diosesmitologicos:odin
/summon diosesmitologicos:thor
/summon diosesmitologicos:loki
/summon diosesmitologicos:ra
/summon diosesmitologicos:anubis
/summon diosesmitologicos:quetzalcoatl
/summon diosesmitologicos:tlaloc
/summon diosesmitologicos:amaterasu
/summon diosesmitologicos:susanoo
/summon diosesmitologicos:atenea
/summon diosesmitologicos:shiva
/summon diosesmitologicos:huitzilopochtli
```

## Instalar

1. Instala Minecraft Forge 1.20.1 versión 47.2.0.
2. Copia el archivo `diosesmitologicos-1.0.0.jar` a la carpeta `mods`.
3. Entra a un mundo y busca los tótems, armas y huevos en la pestaña
   creativa **Dioses Mitológicos**.

## Compilar el .jar (si tienes solo la fuente)

Necesitas JDK 17. En la carpeta del proyecto ejecuta:

```
./gradlew build        (Linux/Mac)
gradlew.bat build      (Windows)
```

El .jar queda en `build/libs/diosesmitologicos-1.0.0.jar`.

## Cómo está hecho

Todo el mod se genera desde una sola tabla en `generador.py` (15 dioses). Una
enum `GodType` guarda las estadísticas, el ataque, el arma, la paleta de
bloques del templo y el loot de cada dios; una sola clase `GodBossEntity`
sirve para los 15 y `TempleBuilder` construye el dungeon. Las skins y los
iconos también los dibuja el generador. Si quieres cambiar la vida, el daño
o el loot de un dios, edita su línea en la tabla y corre
`python3 generador.py`.

## Advertencia

El código está revisado pero todavía no se ha compilado en ningún lado.
Si la compilación marca algún error, mándame el mensaje de error y lo corrijo.
