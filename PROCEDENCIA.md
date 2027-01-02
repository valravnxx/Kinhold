# De dónde sale cada cosa

- El cúter (`arte/cuter/`), las islas y el código: hechos para este juego. El marinero: modelo y animaciones del proyecto.
- El mar sigue artículos publicados: J. Tessendorf, «Simulating Ocean Water» (2001), y el espectro JONSWAP (Hasselmann y otros, 1973).
- three.js (MIT), que lleva dentro el suavizado FXAA; ws (MIT); esbuild (MIT).
- Tipo de letra IM Fell English, de Igino Marini, licencia SIL OFL 1.1.
- Los movimientos de los heridos (`rec/movimientos.json`): caer y arrodillarse para ayudar o clavar, de la biblioteca Mesh2Motion (CC0); levantarse, cojear y estar dolido, de la base de captura de la Universidad Carnegie Mellon, libre también para uso comercial, en la conversión a BVH de B. Hahne, sin más condiciones. Texto que pide la universidad: «The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.» Todos, pasados a nuestro esqueleto y retocados con `herramientas/movimientos/biblioteca/heridos.py`.
- Los sonidos: generados para este juego con MOSS-SoundEffect v2 (OpenMOSS, licencia Apache 2.0) en el PC de valravnx, y cortados y limpiados con `arte/sonido/prepara.py`. Ninguno sale de una biblioteca.
