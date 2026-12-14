/* =====================================================================
   Imágenes para el juego de ROMPECABEZAS
   ---------------------------------------------------------------------
   Para agregar una imagen nueva:
     1. Copia el archivo (.png, .jpg o .webp) a esta carpeta "imagenes".
        Usa un nombre sin espacios ni tildes, por ejemplo: mi-perro.jpg
     2. Agrega una línea abajo, dentro de los corchetes, copiando el formato:
          { archivo: 'mi-perro.jpg', nombre: 'mi perro', piezas: 12 },
        - archivo: el nombre exacto del archivo (con su extensión).
        - nombre:  lo que dice la voz al terminar el rompecabezas.
        - piezas:  2, 4, 6, 8, 9 o 12 (si no lo pones, son 12).
     3. Guarda este archivo y recarga la página.
   Para quitar una imagen, borra su línea.
   ===================================================================== */
window.IMAGENES_ROMPECABEZAS = [
  { archivo: 'forestin-conaf.png',          nombre: 'Forestín',               piezas: 12 },
  { archivo: 'senales-de-transito.png',     nombre: 'señales de tránsito',    piezas: 12 },
  { archivo: 'ministerio-de-salud.png',     nombre: 'Ministerio de Salud',    piezas: 12 },
  { archivo: 'cars.png',                    nombre: 'Cars',                   piezas: 12 },
  { archivo: 'rayo-mcqueen.png',            nombre: 'Rayo McQueen',           piezas: 12 },
  { archivo: 'prohibido-botar-basura.png',  nombre: 'prohibido botar basura', piezas: 12 },
  { archivo: 'tractor-azul.png',            nombre: 'tractor azul',           piezas: 12 },
  { archivo: 'tractor-con-carro.png',       nombre: 'tractor con carro',      piezas: 12 },
  { archivo: 'forestin-en-el-bosque.png',   nombre: 'Forestín en el bosque',  piezas: 12 },
  { archivo: 'tractor-azul-con-animales.png',   nombre: 'tractor azul con animales', piezas: 12 },
  { archivo: 'chile-se-prepara-incendios.png',  nombre: 'Chile se prepara',          piezas: 12 },
  { archivo: 'senales-de-transito-semaforo.png', nombre: 'señales de tránsito con semáforo', piezas: 12 },
  { archivo: 'abc.jpg',                         nombre: 'el abecedario',             piezas: 12 }
];

/* =====================================================================
   Dibujos para el juego de COLOREAR (carpeta imagenes/colorear)
   ---------------------------------------------------------------------
   Deben ser líneas negras sobre fondo blanco, con las zonas bien cerradas
   (si una línea tiene un hueco, el color se "escapa" a la zona vecina).
   Para agregar uno: copia el archivo a imagenes/colorear y agrega una línea:
          { archivo: 'mi-dibujo.png', nombre: 'mi dibujo' },
   - nombre: lo que dice la voz al elegirlo y al terminar.
   ===================================================================== */
window.IMAGENES_COLOREAR = [
  { archivo: 'tractor-en-el-campo.png',  nombre: 'tractor en el campo' },
  { archivo: 'tractor-con-fardos.png',   nombre: 'tractor con fardos' },
  { archivo: 'rayo-mcqueen-rayo.png',    nombre: 'Rayo McQueen' },
  { archivo: 'amigos-de-cars.png',       nombre: 'amigos de Cars' },
  { archivo: 'cars.png',                 nombre: 'Cars' },
  { archivo: 'senales-de-transito.png',  nombre: 'señales de tránsito' },
  { archivo: 'tractor-azul.png',         nombre: 'tractor azul' },
  { archivo: 'ministerio-de-salud.png',  nombre: 'Ministerio de Salud' },
  { archivo: 'animales-en-la-jungla.png', nombre: 'animales en la jungla' },
  { archivo: 'aviones-y-nubes.png',      nombre: 'aviones y nubes' },
  { archivo: 'iglesia-y-calle.png',      nombre: 'iglesia y calle' }
];
