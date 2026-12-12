#!/usr/bin/env python3
"""Genera las figuras animadas del README (planos en SVG, versión clara y oscura).

Cada figura es un plano: los cuartos son partes del sistema, las puertas son por donde
pasan los datos y lo que se mueve es un dato, un producto o una persona.

Uso:
    pip install fonttools uharfbuzz
    python3 planos.py            # escribe los .svg junto a este archivo

Reglas que siguen todas las figuras:
  - El estado sin animar es el dibujo completo, así se entiende aunque no haya movimiento.
  - Con «reducir movimiento» activado en el sistema, no se anima nada.
  - En pantallas angostas se muestran los textos grandes (.m) y se ocultan los de detalle (.d).
  - El texto va convertido en trazos: se ve igual en cualquier equipo.
"""
import io
import pathlib
import sys
import tempfile
import urllib.request

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

AQUI = pathlib.Path(__file__).resolve().parent
SALIDA = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else AQUI

# National Park, de Ben Hoepner y colaboradores (licencia SIL Open Font License 1.1)
URL_FUENTE = "https://raw.githubusercontent.com/google/fonts/main/ofl/nationalpark/NationalPark%5Bwght%5D.ttf"

# Colores de las zonas: los mismos de las plantillas de planos de ZoneTask
ZONAS = {
    "azul": "#8EACFF", "turquesa": "#76D6D0", "naranja": "#F7B36E", "verde": "#85D69A",
    "lila": "#C68CF1", "rosa": "#F08BA2", "gris": "#B8C2D8",
}
TEMAS = {
    "claro": dict(tinta="#1B2440", suave="#55607A", muro="#1B2440", fino="#8B96AE", rejilla="#EEF1F7",
                  metro="#DCE2EE", papel="#FFFFFF", relleno=.40, fuerte=.55, punto="#1B2440", aro="#FFFFFF"),
    "oscuro": dict(tinta="#EAF0FC", suave="#A3AFC8", muro="#B4C0DA", fino="#6C7890", rejilla="#141B28",
                   metro="#1E2838", papel="#0D1117", relleno=.20, fuerte=.34, punto="#FFFFFF", aro="#0D1117"),
}
SALE = "cubic-bezier(.23,1,.32,1)"      # entrar
MUEVE = "cubic-bezier(.77,0,.175,1)"    # moverse de un lugar a otro


def mezcla(a, b, parte):
    """Color entre a y b; parte = cuánto de b."""
    x, y = (tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in (a, b))
    return "#" + "".join(f"{round(i + (j - i) * parte):02X}" for i, j in zip(x, y))


def leer_fuente():
    cache = pathlib.Path(tempfile.gettempdir()) / "NationalPark-wght.ttf"
    if not cache.exists():
        cache.write_bytes(urllib.request.urlopen(URL_FUENTE, timeout=30).read())
    return cache.read_bytes()


class Letra:
    """Un peso de la fuente: mide textos y los devuelve como trazos."""

    def __init__(self, datos, peso):
        tt = instancer.instantiateVariableFont(TTFont(io.BytesIO(datos)), {"wght": peso})
        b = io.BytesIO()
        tt.save(b)
        self.peso, self.tt, self.orden = peso, tt, tt.getGlyphOrder()
        self.hb = hb.Font(hb.Face(b.getvalue()))
        self.trazos = {}

    def formar(self, texto):
        b = hb.Buffer()
        b.add_str(texto)
        b.guess_segment_properties()
        hb.shape(self.hb, b, {"kern": True, "liga": False})
        return list(zip(b.glyph_infos, b.glyph_positions))

    def ancho(self, texto, cuerpo, aire=0):
        g = self.formar(texto)
        return (sum(p.x_advance for _, p in g) + aire * 1000 * max(0, len(g) - 1)) * cuerpo / 1000

    def trazo(self, gid):
        if gid not in self.trazos:
            pluma = SVGPathPen(self.tt.getGlyphSet(), ntos=lambda n: str(round(n)))
            self.tt.getGlyphSet()[self.orden[gid]].draw(pluma)
            self.trazos[gid] = pluma.getCommands()
        return self.trazos[gid]


_datos = leer_fuente()
LETRAS = {p: Letra(_datos, p) for p in (500, 700, 800)}


class Plano:
    """Junta las piezas de una figura y escribe el SVG."""

    def __init__(self, nombre, ancho, alto, descripcion, tema):
        self.nombre, self.w, self.h, self.desc = nombre, ancho, alto, descripcion
        self.t, self.tema = TEMAS[tema], tema
        self.piezas, self.css, self.usados = [], [], {}
        self.n = 0

    # ---- piezas básicas
    def poner(self, s):
        self.piezas.append(s)

    def texto(self, x, y, s, cuerpo, peso=500, color="tinta", ancla="inicio", clase="", aire=0):
        L = LETRAS[peso]
        w = L.ancho(s, cuerpo, aire)
        if ancla == "medio":
            x -= w / 2
        elif ancla == "fin":
            x -= w
        e = cuerpo / 1000
        partes, av = [], 0
        for info, pos in L.formar(s):
            d = L.trazo(info.codepoint)
            if d:
                ref = f"g{peso // 100}_{info.codepoint}"
                self.usados[ref] = d
                partes.append(f'<use href="#{ref}" x="{round(av + pos.x_offset)}"/>')
            av += pos.x_advance + aire * 1000
        c = self.t.get(color, color)
        cl = f' class="{clase}"' if clase else ""
        self.poner(f'<g{cl}><g transform="translate({x:.1f} {y:.1f}) scale({e:.4f} {-e:.4f})" fill="{c}">{"".join(partes)}</g></g>')
        return w

    def rejilla(self, x0, y0, x1, y1, paso, cada=4):
        """Rejilla del editor de ZoneTask: celdas finas y una línea más marcada cada metro."""
        fina, gruesa = [], []
        n = 0
        x = x0
        while x <= x1 + .1:
            (gruesa if n % cada == 0 else fina).append(f"M{x:g} {y0:g}V{y1:g}")
            x += paso; n += 1
        n, y = 0, y0
        while y <= y1 + .1:
            (gruesa if n % cada == 0 else fina).append(f"M{x0:g} {y:g}H{x1:g}")
            y += paso; n += 1
        self.poner(f'<path d="{"".join(fina)}" stroke="{self.t["rejilla"]}" stroke-width="1" fill="none"/>'
                   f'<path d="{"".join(gruesa)}" stroke="{self.t["metro"]}" stroke-width="1.25" fill="none"/>')

    def zona(self, x0, y0, x1, y1, color, clase="", opacidad=None):
        o = self.t["relleno"] if opacidad is None else opacidad
        cl = f' class="{clase}"' if clase else ""
        self.poner(f'<rect{cl} x="{x0:g}" y="{y0:g}" width="{x1 - x0:g}" height="{y1 - y0:g}" fill="{ZONAS[color]}" fill-opacity="{o}"/>')

    def muros(self, d, grosor=7, clase="muro", color="muro"):
        self.poner(f'<path class="{clase}" d="{d}" fill="none" stroke="{self.t[color]}" stroke-width="{grosor}" stroke-linecap="square" pathLength="1"/>')

    def puerta(self, x, y, largo, sentido, clase="puerta"):
        """Hoja y arco de una puerta. (x, y) es la bisagra.
        sentido: dos letras, hacia dónde corre el hueco y hacia dónde abre (der, izq, arr, aba)."""
        v = {"d": (1, 0), "i": (-1, 0), "r": (0, -1), "a": (0, 1)}
        (hx, hy), (ax, ay) = v[sentido[0]], v[sentido[1]]
        fx, fy = x + ax * largo, y + ay * largo       # punta de la hoja abierta
        cx, cy = x + hx * largo, y + hy * largo       # donde cierra
        barrido = 1 if (ax * hy - ay * hx) > 0 else 0
        self.poner(f'<path class="{clase}" d="M{x:g} {y:g}L{fx:g} {fy:g}A{largo:g} {largo:g} 0 0 {barrido} {cx:g} {cy:g}" fill="none" stroke="{self.t["fino"]}" stroke-width="2"/>')

    def tono(self, color):
        """El color de una zona, con contraste suficiente para líneas y textos sobre ella."""
        return mezcla(ZONAS[color], "#1B2440", .58) if self.tema == "claro" else ZONAS[color]

    def mueble(self, tipo, x, y, color, e=1, clase=""):
        """Símbolos de línea, como el mobiliario de un plano."""
        d = {
            "telefono": "M6 0H82A6 6 0 0 1 88 6V40A6 6 0 0 1 82 46H6A6 6 0 0 1 0 40V6A6 6 0 0 1 6 0ZM76 0V46M14 14H52M14 23H62M14 32H42",
            "ventana": "M6 0H82A6 6 0 0 1 88 6V62A6 6 0 0 1 82 68H6A6 6 0 0 1 0 62V6A6 6 0 0 1 6 0ZM0 16H88M28 16V68M38 28H76M38 40H76M38 52H60",
            "servidor": "".join(f"M5 {y0}H77A5 5 0 0 1 82 {y0 + 5}V{y0 + 15}A5 5 0 0 1 77 {y0 + 20}H5A5 5 0 0 1 0 {y0 + 15}V{y0 + 5}A5 5 0 0 1 5 {y0}ZM12 {y0 + 10}H14M24 {y0 + 10}H50" for y0 in (0, 25, 50)),
            "datos": "M0 11A28 11 0 0 1 56 11V59A28 11 0 0 1 0 59ZM0 11A28 11 0 0 0 56 11M0 27A28 11 0 0 0 56 27M0 43A28 11 0 0 0 56 43",
            "lista": "M6 0H54A6 6 0 0 1 60 6V64A6 6 0 0 1 54 70H6A6 6 0 0 1 0 64V6A6 6 0 0 1 6 0ZM11 19L16 24L25 14M33 20H49M11 37L16 42L25 32M33 38H49M11 55L16 60L25 50M33 56H49",
            "cajas": "M0 34H34V68H0ZM38 34H72V68H38ZM19 0H53V30H19ZM17 34V46M55 34V46M36 0V11",
        }[tipo]
        cl = f' class="{clase}"' if clase else ""
        self.poner(f'<path{cl} transform="translate({x:g} {y:g}) scale({e:g})" d="{d}" fill="none" stroke="{self.tono(color)}" stroke-width="{3 / e:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')

    # ---- animación
    def cuadros(self, selector, total, pasos, extra=""):
        """pasos: [(segundo, 'propiedades', curva_hasta_el_siguiente)]"""
        self.n += 1
        nom = f"k{self.n}"
        k = []
        for p in pasos:
            s, prop = p[0], p[1]
            curva = f";animation-timing-function:{p[2]}" if len(p) > 2 and p[2] else ""
            k.append(f"{round(100 * s / total, 3):g}%{{{prop}{curva}}}")
        self.css.append(f"@keyframes {nom}{{{''.join(k)}}}{selector}{{animation:{nom} {total:g}s {extra or 'linear infinite'}}}")

    def escribir(self, abajo=None):
        """abajo: hasta dónde llega el dibujo. Recorta el margen para que los muros queden al borde."""
        vista = f"25 25 {self.w - 50} {abajo - 25}" if abajo else f"0 0 {self.w} {self.h}"
        defs = "".join(f'<path id="{k}" d="{d}"/>' for k, d in sorted(self.usados.items()))
        css = (".m{display:none}@media (max-width:560px){.d{display:none}.m{display:inline}}"
               + "".join(self.css)
               + "@media (prefers-reduced-motion:reduce){*{animation:none!important}.mov{display:none}}")
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vista}" role="img" aria-label="{self.desc}">'
               f"<title>{self.desc}</title><style>{css}</style><defs>{defs}</defs>{''.join(self.piezas)}</svg>\n")
        f = SALIDA / f"{self.nombre}-{self.tema}.svg"
        f.write_text(svg, encoding="utf-8")
        print(f"{f.name:28s} {len(svg) / 1024:6.1f} KB")


# ============================================================ figura 1: portada
def portada(tema):
    p = Plano("portada", 1200, 640, "Plano de una casa con siete espacios: Arturo Chavarría, desarrollador web full stack, "
              "y los cuartos Móvil, Interfaz, Servidor, Datos, Pruebas y Despliegue. Un punto recorre todos.", tema)
    cuartos = [  # nombre, caja, color, tecnologías
        ("Móvil", (30, 300, 315, 560), "turquesa", ["Kotlin", "Jetpack Compose", "React Native"]),
        ("Interfaz", (315, 300, 600, 560), "azul", ["React", "TypeScript", "Angular", "Tailwind CSS"]),
        ("Servidor", (600, 300, 885, 560), "lila", ["Laravel", ".NET", "Spring Boot", "Node.js"]),
        ("Datos", (885, 300, 1170, 560), "naranja", ["MySQL", "SQL Server", "Firestore"]),
        ("Pruebas", (954, 30, 1170, 300), "verde", ["PHPUnit", "xUnit", "PHPStan"]),
        ("Despliegue", (738, 30, 954, 300), "rosa", ["Docker", "GitHub Actions", "Nginx"]),
    ]
    p.rejilla(30, 30, 1170, 560, 19, 5)
    for i, (n, c, col, _) in enumerate(cuartos):
        p.zona(*c, col, f"z z{i}")
        p.zona(*c, col, f"f f{i}", p.t["fuerte"])

    # recorrido por donde pasa el punto
    p.poner(f'<path d="M30 256H268V516H1124V256H268" fill="none" stroke="{p.t["fino"]}" stroke-width="2.5" stroke-dasharray="1 9" stroke-linecap="round"/>')
    for x, y, s in [(30, 284, "rd"), (296, 300, "ia"), (315, 544, "rd"), (600, 544, "rd"), (885, 544, "rd"), (1152, 300, "ir"), (954, 284, "ri"), (738, 284, "ri")]:
        p.puerta(x, y, 56, s)
    p.muros("M30 300H240M296 300H1096M1152 300H1170M738 30V228M738 284V300M954 30V228M954 284V300"
            "M315 300V488M315 544V560M600 300V488M600 544V560M885 300V488M885 544V560", 5, "muro m2")
    p.muros("M30 228V30H1170V560H30V284", 9, "muro m1")

    # rótulos
    nombre = 88 * 636 / LETRAS[800].ancho("Arturo Chavarría", 88, -.015)
    p.texto(62, 128, "Arturo Chavarría", nombre, 800, aire=-.015)
    p.texto(65, 186, "Desarrollador web full stack", 36, 500, "suave", clase="d")
    p.texto(65, 192, "Desarrollador web full stack", 46, 500, "suave", clase="m")
    for n, (x0, y0, x1, y1), _, tec in cuartos:
        p.texto(x0 + 26, y0 + 50, n, 31, 700, clase="d")
        for j, s in enumerate(tec):
            p.texto(x0 + 26, y0 + 86 + j * 28, s, 22, 500, "suave", clase="d")
        cuerpo = min(44, 44 * (x1 - x0 - 34) / LETRAS[700].ancho(n, 44))
        p.texto(x0 + 18, y0 + 62, n, cuerpo, 700, clase="m")

    for tipo, col, d, m in [("telefono", "turquesa", (56, 484, 1), (52, 408, 1.5)), ("ventana", "azul", (488, 366, 1), (345, 392, 1.5)),
                            ("servidor", "lila", (778, 364, 1), (630, 390, 1.5)), ("datos", "naranja", (1036, 364, 1), (918, 388, 1.5)),
                            ("lista", "verde", (1095, 104, 1), (978, 122, 1.35)), ("cajas", "rosa", (765, 190, .74), (764, 126, 1.35))]:
        p.mueble(tipo, d[0], d[1], col, d[2], "d")
        p.mueble(tipo, m[0], m[1], col, m[2], "m")

    # cota: lo que abarca
    t = p.t
    cota = "De la pantalla a la base de datos"
    libre = LETRAS[500].ancho(cota, 23) / 2 + 18
    p.poner(f'<path class="d" d="M30 606H{600 - libre:.0f}M{600 + libre:.0f} 606H1170M30 594V618M1170 594V618" fill="none" stroke="{t["fino"]}" stroke-width="2"/>')
    p.texto(600, 614, cota, 23, 500, "suave", "medio", "d")

    # el punto que recorre
    p.poner(f'<g class="mov" id="pt"><circle r="22" fill="{t["punto"]}" fill-opacity=".14"/><circle r="11" fill="{t["punto"]}" stroke="{t["aro"]}" stroke-width="3"/></g>')

    # movimiento
    paradas = [(268, 256), (268, 516), (457, 516), (742, 516), (1124, 516), (1124, 256), (846, 256), (268, 256)]
    tramo, espera = 2.6, 1.5
    total = tramo * 7
    k = []
    for i, (x, y) in enumerate(paradas):
        llega = i * tramo
        k.append((llega, f"transform:translate({x}px,{y}px)", None))
        if i < 7:
            k.append((llega + espera, f"transform:translate({x}px,{y}px)", MUEVE))
    p.css.append("#pt{transform:translate(268px,256px)}")
    p.cuadros("#pt", total, k, "linear 2s infinite both")
    p.css.append(".f{opacity:0}")
    for i in range(6):
        a = (i + 1) * tramo
        p.cuadros(f".f{i}", total, [(0, "opacity:0"), (a - .45, "opacity:0", SALE), (a + .1, "opacity:1"), (a + espera, "opacity:1", SALE), (a + espera + .9, "opacity:0"), (total, "opacity:0")], "linear 2s infinite both")
    # entrada: se levantan los muros y se pintan los cuartos, como al cargar una plantilla
    p.css.append("@keyframes traza{from{stroke-dashoffset:1}}.muro{stroke-dasharray:1}.m1{animation:traza 1.5s " + MUEVE + " both}.m2{animation:traza 1.5s .25s " + MUEVE + " both}")
    p.css.append("@keyframes pinta{from{opacity:0}}.z{animation:pinta .7s " + SALE + " both}" + "".join(f".z{i}{{animation-delay:{.7 + i * .12:.2f}s}}" for i in range(6)))
    p.escribir(626)


# ============================================================ figura 2: ZoneTask
def zonetask(tema):
    """La plantilla «Small office» con sus medidas reales (30 × 20 celdas de 25 cm) y el reporte por zona."""
    p = Plano("zonetask", 1200, 560, "Plano de una oficina con seis zonas y sus tareas. Las tareas vencidas salen de cada zona "
              "y se suman en el reporte de tareas vencidas por zona.", tema)
    t, X, Y, C = p.t, 30, 34, 20
    zonas = [  # nombre, x, y, ancho, alto (proporciones de la plantilla), color, tareas hechas, vencidas
        ("Recepción", 0, 0, .6, .25, "azul", 3, 0), ("Oficina abierta", 0, .25, .6, .5, "gris", 4, 2),
        ("Reuniones", .6, 0, .4, .5, "turquesa", 2, 1), ("Cocina", 0, .75, .3, .25, "naranja", 1, 3),
        ("Baño", .3, .75, .3, .25, "verde", 2, 1), ("Bodega", .6, .5, .4, .5, "lila", 3, 2),
    ]
    A, H = 30 * C, 20 * C
    caja = lambda z: (X + z[1] * A, Y + z[2] * H, X + (z[1] + z[3]) * A, Y + (z[2] + z[4]) * H)
    p.rejilla(X, Y, X + A, Y + H, C, 4)
    for i, z in enumerate(zonas):
        p.zona(*caja(z), z[5], f"z z{i}")
    for i, z in enumerate(zonas):
        x0, y0, x1, y1 = caja(z)
        p.poner(f'<rect class="z z{i}" x="{x0 + 2:g}" y="{y0 + 2:g}" width="{x1 - x0 - 4:g}" height="{y1 - y0 - 4:g}" fill="none" stroke="{p.tono(z[5])}" stroke-width="2.5"/>')
        p.texto(x0 + 18, y0 + 36, z[0], 24, 700, clase=f"d z z{i}")
        p.texto(x0 + 14, y0 + 40, z[0], min(34, 34 * (x1 - x0 - 24) / LETRAS[700].ancho(z[0], 34)), 700, clase="m")
    p.muros(f"M{X} {Y}H{X + A}V{Y + H}H{X}Z", 8, "borde")

    # reporte
    RX, filas = 712, sorted([z for z in zonas if z[7]], key=lambda z: -z[7])
    p.texto(RX, 62, "Tareas vencidas por zona", 30, 700, clase="d")
    p.texto(RX, 66, "Vencidas por zona", 44, 700, clase="m")
    fila_y = {z[0]: 112 + i * 66 for i, z in enumerate(filas)}
    for z in filas:
        y = fila_y[z[0]]
        p.texto(RX, y + 27, z[0], 24, 500, "suave", clase="d")
        p.texto(RX, y + 30, z[0], 33, 500, "suave", clase="m")
        p.texto(1168, y + 28, str(z[7]), 27, 700, "tinta", "fin", clase=f"tt tt{filas.index(z)}")
        p.poner(f'<path d="M{RX} {y + 50}H1170" stroke="{t["metro"]}" stroke-width="2"/>')

    # tareas: cuadros de 26; las hechas llevan visto, las vencidas viajan al reporte
    total, n = 13, 0
    tam, sep = 28, 38
    for i, z in enumerate(zonas):
        x0, y0, x1, y1 = caja(z)
        col = p.tono(z[5])
        for j in range(z[6] + z[7]):
            x, y = x0 + 18 + j * sep, y1 - 18 - tam
            if y1 - y0 < 110:                        # zonas bajas: las tareas van junto al nombre
                y = y1 - 12 - tam
            if j < z[6]:
                p.poner(f'<g transform="translate({x:g} {y:g})"><rect width="{tam}" height="{tam}" rx="5" fill="{t["papel"]}" stroke="{col}" stroke-width="2.5"/>'
                        f'<path class="v v{i}" d="M7 14.5L12.5 20L21.5 9" fill="none" stroke="{col}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" pathLength="1"/></g>')
            else:
                p.poner(f'<rect x="{x:g}" y="{y:g}" width="{tam}" height="{tam}" rx="5" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="4 4"/>')
                k = j - z[6]
                fx, fy = 950 + k * sep, fila_y[z[0]] + 4
                p.poner(f'<g class="mv" id="o{n}"><rect width="{tam}" height="{tam}" rx="5" fill="{col}"/><path d="M14 7V15M14 20.5V21" stroke="{t["papel"]}" stroke-width="3.5" stroke-linecap="round"/></g>')
                p.css.append(f"#o{n}{{transform:translate({fx:g}px,{fy:g}px)}}")
                sale = 3.4 + n * .22
                p.cuadros(f"#o{n}", total, [
                    (0, f"transform:translate({x:g}px,{y:g}px);opacity:0"), (1.4 + i * .1, f"transform:translate({x:g}px,{y:g}px);opacity:0", SALE),
                    (1.8 + i * .1, f"transform:translate({x:g}px,{y:g}px);opacity:1"), (sale, f"transform:translate({x:g}px,{y:g}px);opacity:1", MUEVE),
                    (sale + 1.1, f"transform:translate({fx:g}px,{fy:g}px);opacity:1"), (total - .6, f"transform:translate({fx:g}px,{fy:g}px);opacity:1", SALE),
                    (total - .1, f"transform:translate({fx:g}px,{fy:g}px);opacity:0"), (total, f"transform:translate({x:g}px,{y:g}px);opacity:0")])
                n += 1
        p.cuadros(f".v{i}", total, [(0, "stroke-dashoffset:1"), (1.9 + i * .14, "stroke-dashoffset:1", SALE), (2.4 + i * .14, "stroke-dashoffset:0"), (total, "stroke-dashoffset:0")])
    p.css.append(".v{stroke-dasharray:1}")
    for i in range(len(filas)):
        p.cuadros(f".tt{i}", total, [(0, "opacity:0"), (6.4 + i * .12, "opacity:0", SALE), (6.9 + i * .12, "opacity:1"), (total - .6, "opacity:1", SALE), (total - .1, "opacity:0"), (total, "opacity:0")])

    # cotas con las medidas reales de la plantilla
    for txt, d, pos in [("7,5 m", f"M{X} {Y + H + 40}H{X + A / 2 - 46}M{X + A / 2 + 46} {Y + H + 40}H{X + A}M{X} {Y + H + 29}V{Y + H + 51}M{X + A} {Y + H + 29}V{Y + H + 51}", (X + A / 2, Y + H + 48))]:
        p.poner(f'<path class="d" d="{d}" fill="none" stroke="{t["fino"]}" stroke-width="2"/>')
        p.texto(*pos, txt, 23, 500, "suave", "medio", "d")
    p.texto(RX, Y + H + 48, "Datos de ejemplo", 21, 500, "suave", clase="d")
    p.css.append("@keyframes pinta{from{opacity:0}}.z{animation:pinta .7s " + SALE + " both}" + "".join(f".z{i}{{animation-delay:{.2 + i * .14:.2f}s}}" for i in range(6)))
    p.escribir(Y + H + 56)


# ============================================================ figura 3: Ciclo Finca 4
def ciclofinca(tema):
    """El local en planta: por dónde sale un producto y por dónde vuelve al inventario."""
    p = Plano("ciclo-finca", 1200, 560, "Plano de una tienda: los productos salen del inventario al mostrador y de ahí al cliente. "
              "Si el pedido no se retira a tiempo o se devuelve, el producto vuelve al inventario.", tema)
    t = p.t
    ARR, ABA = 336, 462          # carril de ida y carril de vuelta
    p.rejilla(30, 30, 1170, 530, 20, 5)
    p.zona(30, 30, 320, 530, "naranja", "z z0")
    p.zona(320, 30, 1170, 178, "lila", "z z1")
    p.zona(320, 178, 664, 530, "gris", "z z2")
    p.zona(664, 178, 917, 530, "azul", "z z3")
    p.zona(917, 178, 1170, 530, "verde", "z z4")

    punt = lambda d: p.poner(f'<path d="{d}" fill="none" stroke="{t["fino"]}" stroke-width="2.5" stroke-dasharray="1 9" stroke-linecap="round"/>')
    punt(f"M206 {ARR}H338")
    punt(f"M560 {ARR}H1060V{ABA}H560")
    flecha = lambda x, y, s: p.poner(f'<path d="M{x - 7 * s:g} {y - 8}L{x + 5 * s:g} {y}L{x - 7 * s:g} {y + 8}" fill="none" stroke="{t["fino"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    flecha(612, ARR, 1); flecha(872, ARR, 1); flecha(1012, ABA, -1); flecha(790, ABA, -1); flecha(244, ARR, 1)

    for x, y, s in [(320, ARR + 28, "ri"), (664, ARR + 28, "rd"), (917, ARR + 28, "rd"), (664, ABA - 28, "ai"), (917, ABA - 28, "ai")]:
        p.puerta(x, y, 56, s)
    p.muros(f"M320 30V{ARR - 28}M320 {ARR + 28}V530M320 178H1170"
            + "".join(f"M{x} 178V{ARR - 28}M{x} {ARR + 28}V{ABA - 28}M{x} {ABA + 28}V530" for x in (664, 917)), 5, "muro m2")
    p.muros("M30 30H1170V530H30Z", 9, "muro m1")

    for n, x, y in [("Proveedores", 54, 82), ("Reporte semanal", 344, 82), ("Inventario", 344, 230), ("Mostrador", 688, 230), ("Cliente", 941, 230)]:
        p.texto(x, y, n, 31, 700, clase="d")
    for n, x, y, a in [("Proveedores", 48, 88, 254), ("Reporte semanal", 340, 92, 600), ("Inventario", 338, 238, 300), ("Mostrador", 680, 236, 222), ("Cliente", 932, 236, 222)]:
        p.texto(x, y, n, min(44, 44 * a / LETRAS[700].ancho(n, 44)), 700, clase="m")
    for s, x, y in [("Lee la factura XML", 54, 116), ("y avisa si el costo cambió", 54, 144), ("Ventas y existencias, por correo, cada semana", 344, 118),
                    ("Espera a que lo retiren", 688, 262), ("Retira o devuelve", 941, 262)]:
        p.texto(x, y, s, 21, 500, "suave", clase="d")

    # factura del proveedor
    c = p.tono("naranja")
    p.poner(f'<g transform="translate(96 286)"><path d="M6 0H74L104 30V126A6 6 0 0 1 98 132H6A6 6 0 0 1 0 126V6A6 6 0 0 1 6 0Z" fill="{t["papel"]}" stroke="{c}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M74 0V30H104M18 34H54M18 54H86M18 74H86M18 94H50" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>')
    p.poner(f'<g id="al"><circle cx="196" cy="408" r="21" fill="{c}"/><path d="M196 418V399M188 406L196 398L204 406" fill="none" stroke="{t["papel"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>')

    # barras del reporte
    c = p.tono("lila")
    for i, h in enumerate((34, 52, 40, 70, 58, 84)):
        p.poner(f'<rect class="b b{i}" x="{956 + i * 32}" y="{154 - h}" width="20" height="{h}" rx="3" fill="{c}"/>')

    # estante: ocho espacios, dos de los cuales se mueven
    c = p.tono("gris")
    sitio = lambda i: (352 + (i % 4) * 50, ARR - 18 + (i // 4) * (ABA - ARR))
    for i in range(8):
        x, y = sitio(i)
        p.poner(f'<rect x="{x}" y="{y}" width="36" height="36" rx="5" fill="none" stroke="{c}" stroke-width="2" stroke-dasharray="4 4"/>')
        if i not in (3, 7):
            p.poner(f'<rect x="{x}" y="{y}" width="36" height="36" rx="5" fill="{c}" fill-opacity=".55"/>')

    # reloj del mostrador
    c = p.tono("azul")
    p.poner(f'<g transform="translate(790 {ARR - 4})"><circle r="30" fill="none" stroke="{t["fino"]}" stroke-opacity=".45" stroke-width="6"/>'
            f'<circle id="reloj" r="30" fill="none" stroke="{c}" stroke-width="6" pathLength="1" stroke-dasharray="1" transform="rotate(-90)"/></g>')
    total = 16
    x3, y3 = sitio(3); x7, y7 = sitio(7)
    mx, my, cx = 790 - 18, ARR - 22, 1060 - 18
    ya, yb = ARR - 18, ABA - 18
    T = lambda x, y: f"transform:translate({x:g}px,{y:g}px)"

    # A: nadie lo retira, se vence el plazo y vuelve
    c = p.tono("azul")
    p.poner(f'<g id="pa"><rect width="36" height="36" rx="5" fill="{c}"/><path d="M18 0V12" stroke="{t["papel"]}" stroke-width="3"/></g>')
    p.css.append(f"#pa{{{T(x3, y3)}}}")
    p.cuadros("#pa", total, [(0, T(x3, y3)), (.6, T(x3, y3), MUEVE), (2.2, T(mx, my)), (4.6, T(mx, my), MUEVE), (5.2, T(mx, yb), MUEVE), (6.8, T(560, yb), MUEVE), (7.5, T(x3, y3)), (total, T(x3, y3))])
    p.cuadros("#reloj", total, [(0, "stroke-dashoffset:0;opacity:0"), (2.1, "stroke-dashoffset:0;opacity:0"), (2.3, "stroke-dashoffset:0;opacity:1"), (4.5, "stroke-dashoffset:1;opacity:1"), (4.7, "stroke-dashoffset:1;opacity:0"),
                                (9.3, "stroke-dashoffset:0;opacity:0"), (9.5, "stroke-dashoffset:0;opacity:1"), (10.3, "stroke-dashoffset:.35;opacity:1"), (10.5, "stroke-dashoffset:.35;opacity:0"), (total, "stroke-dashoffset:.35;opacity:0")])
    # B: se vende y después lo devuelven
    c = p.tono("verde")
    p.poner(f'<g id="pb"><rect width="36" height="36" rx="5" fill="{c}"/><path d="M18 0V12" stroke="{t["papel"]}" stroke-width="3"/></g>')
    p.css.append(f"#pb{{{T(x7, y7)}}}")
    p.cuadros("#pb", total, [(0, T(x7, y7)), (7.7, T(x7, y7), MUEVE), (8.2, T(560, ya), MUEVE), (9.4, T(mx, my)), (10.4, T(mx, my), MUEVE), (11.6, T(cx, ya)), (12.4, T(cx, ya), MUEVE), (12.9, T(cx, yb), MUEVE), (14.9, T(x7, y7)), (total, T(x7, y7))])
    # rótulos del carril de vuelta: se encienden cuando toca
    for ident, s, x, a, b in [("ra", "Venció el plazo", 688, 4.6, 6.9), ("rb", "Devolución", 941, 12.4, 14.6)]:
        p.texto(x, 512, s, 23, 700, clase=f"d {ident}")
        p.cuadros(f".{ident}", total, [(0, "opacity:.72"), (a - .1, "opacity:.72", SALE), (a + .3, "opacity:1"), (b, "opacity:1", SALE), (b + .6, "opacity:.72"), (total, "opacity:.72")])
    # reporte semanal: las barras crecen de vez en cuando
    p.css.append(".b{transform-box:fill-box;transform-origin:50% 100%}")
    for i in range(6):
        p.cuadros(f".b{i}", total, [(0, "transform:scaleY(1)"), (13.2 + i * .08, "transform:scaleY(1)", SALE), (13.5 + i * .08, "transform:scaleY(.25)", SALE), (14.4 + i * .08, "transform:scaleY(1)"), (total, "transform:scaleY(1)")])
    p.css.append("#al{transform-box:fill-box;transform-origin:center}")
    p.cuadros("#al", 4, [(0, "transform:scale(1)"), (2.8, "transform:scale(1)", SALE), (3.1, "transform:scale(1.14)", SALE), (3.6, "transform:scale(1)"), (4, "transform:scale(1)")])
    p.css.append("@keyframes traza{from{stroke-dashoffset:1}}.muro{stroke-dasharray:1}.m1{animation:traza 1.4s " + MUEVE + " both}.m2{animation:traza 1.4s .2s " + MUEVE + " both}")
    p.escribir(537)


# ============================================================ figura 4: Cine Manager
def cine(tema):
    """Cada puerta pide un nivel mínimo, igual que el middleware role.min del proyecto."""
    p = Plano("cine-manager", 1200, 400, "Plano de cuatro cuartos en fila: cliente, cajero, administrador y propietario. "
              "Cada persona avanza hasta el cuarto de su nivel y no puede pasar al siguiente.", tema)
    t, Y = p.t, 268
    xs = [30, 315, 600, 885, 1170]
    niveles = [("Cliente", "verde", ["Registro, perfil", "y contacto"]), ("Cajero", "turquesa", ["Entrada al panel"]),
               ("Administrador", "azul", ["Películas, géneros,", "personas y cuentas"]), ("Propietario", "lila", ["Cuentas de otros", "administradores"])]
    p.rejilla(30, 30, 1170, 370, 19, 5)
    for i, (n, col, _) in enumerate(niveles):
        p.zona(xs[i], 30, xs[i + 1], 370, col, f"z z{i}")
    p.poner(f'<path d="M30 {Y}H1060" fill="none" stroke="{t["fino"]}" stroke-width="2.5" stroke-dasharray="1 9" stroke-linecap="round"/>')
    for x in (30, 315, 600, 885):
        p.puerta(x, Y + 34, 68, "rd")
    p.muros("".join(f"M{x} 30V{Y - 34}M{x} {Y + 34}V370" for x in xs[1:4]), 5, "muro m2")
    p.muros(f"M30 {Y - 34}V30H1170V370H30V{Y + 34}", 9, "muro m1")
    for i, (n, col, det) in enumerate(niveles):
        p.texto(xs[i] + 26, 82, n, 31, 700, clase="d")
        p.texto(xs[i] + 18, 92, n, min(46, 46 * 250 / LETRAS[700].ancho(n, 46)), 700, clase="m")
        for j, d in enumerate(det):
            p.texto(xs[i] + 26, 116 + j * 28, d, 22, 500, "suave", clase="d")
    # la puerta que no se abre
    rosa = mezcla(ZONAS["rosa"], "#8A1538", .45) if tema == "claro" else ZONAS["rosa"]
    p.poner(f'<path id="no" d="M315 {Y - 30}V{Y + 30}" stroke="{rosa}" stroke-width="9" stroke-linecap="round" opacity="0"/>')
    # personas: entra primero la que llega más lejos
    total, fin = 14, [190, 475, 760, 1045]
    T = lambda x: f"transform:translate({x:g}px,{Y}px)"
    for i in range(4):
        c = p.tono(niveles[i][1])
        p.poner(f'<g id="p{i}"><path d="M-23 25A23 21 0 0 1 23 25Z" fill="{c}"/><circle cy="-12" r="13" fill="{c}" stroke="{t["papel"]}" stroke-width="3"/></g>')
        p.css.append(f"#p{i}{{{T(fin[i])}}}")
        a = .3 + (3 - i) * 1.0
        llega = a + .9 + i * .45
        k = [(0, T(-40)), (a, T(-40), MUEVE), (llega, T(fin[i]))]
        if i == 0:
            k += [(6.4, T(fin[0]), MUEVE), (7.2, T(276)), (7.9, T(276), MUEVE), (8.7, T(fin[0]))]
        k += [(total - .5, T(fin[i]) + ";opacity:1", SALE), (total - .05, T(fin[i]) + ";opacity:0"), (total, T(-40) + ";opacity:0")]
        k[0] = (0, T(-40) + ";opacity:1", None)
        p.cuadros(f"#p{i}", total, k)
    p.cuadros("#no", total, [(0, "opacity:0"), (6.9, "opacity:0", SALE), (7.15, "opacity:1"), (8, "opacity:1", SALE), (8.5, "opacity:0"), (total, "opacity:0")])
    p.css.append("@keyframes traza{from{stroke-dashoffset:1}}.muro{stroke-dasharray:1}.m1{animation:traza 1.3s " + MUEVE + " both}.m2{animation:traza 1.3s .2s " + MUEVE + " both}")
    p.escribir(377)


# ============================================================ figura 5: Indexa
def indexa(tema):
    """Un cambio hecho sin conexión espera en el teléfono y pasa a los demás equipos al volver la señal."""
    p = Plano("indexa", 1200, 400, "Plano de tres cuartos: teléfono, nube y computadora. Un cambio hecho sin conexión espera "
              "en el teléfono; cuando vuelve la señal pasa por la nube y aparece en la computadora.", tema)
    t, Y = p.t, 238
    p.rejilla(30, 30, 1170, 370, 19, 5)
    p.zona(30, 30, 410, 370, "turquesa"); p.zona(410, 30, 790, 370, "azul"); p.zona(790, 30, 1170, 370, "naranja")
    p.poner(f'<path d="M356 {Y}H868" fill="none" stroke="{t["fino"]}" stroke-width="2.5" stroke-dasharray="1 9" stroke-linecap="round"/>')
    p.puerta(790, Y + 32, 64, "rd")
    p.muros(f"M410 30V{Y - 32}M410 {Y + 32}V370M790 30V{Y - 32}M790 {Y + 32}V370", 5, "muro m2")
    p.muros("M30 30H1170V370H30Z", 9, "muro m1")
    for n, x, det in [("Teléfono", 30, "Guarda el cambio sin señal"), ("Nube", 410, "Lo copia en Firestore"), ("Computadora", 790, "Muestra el mismo cambio")]:
        p.texto(x + 26, 82, n, 31, 700, clase="d")
        p.texto(x + 18, 92, n, 46, 700, clase="m")
        p.texto(x + 26, 114, det, 20.5, 500, "suave", clase="d")
    total = 12
    # listas en los dos equipos
    for lado, x, col in [("a", 66, "turquesa"), ("b", 890, "naranja")]:
        c = p.tono(col)
        p.poner(f'<rect x="{x}" y="146" width="{250 if lado == "a" else 244}" height="192" rx="{16 if lado == "a" else 8}" fill="{t["papel"]}" stroke="{c}" stroke-width="3"/>')
        for i, largo in enumerate((120, 92, 138)):
            y = 176 + i * 48
            p.poner(f'<rect x="{x + 22}" y="{y}" width="30" height="30" rx="6" fill="none" stroke="{c}" stroke-width="3"/><path d="M{x + 68} {y + 15}H{x + 68 + largo}" stroke="{t["fino"]}" stroke-width="6" stroke-linecap="round"/>')
            if i != 2:
                ident = f' id="q{lado}"' if i == 1 else ""
                p.poner(f'<g{ident}><rect x="{x + 22}" y="{y}" width="30" height="30" rx="6" fill="{c}"/><path d="M{x + 30} {y + 16}L{x + 35.5} {y + 21.5}L{x + 45} {y + 10}" fill="none" stroke="{t["papel"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>')
    p.cuadros("#qa", total, [(0, "opacity:0"), (.8, "opacity:0", SALE), (1.1, "opacity:1"), (total - .5, "opacity:1", SALE), (total - .1, "opacity:0"), (total, "opacity:0")])
    p.cuadros("#qb", total, [(0, "opacity:0"), (7.1, "opacity:0", SALE), (7.4, "opacity:1"), (total - .5, "opacity:1", SALE), (total - .1, "opacity:0"), (total, "opacity:0")])
    # nube
    c = p.tono("azul")
    p.poner(f'<path id="nb" d="M556 {Y + 34}A30 30 0 0 1 560 {Y - 26}A44 44 0 0 1 645 {Y - 34}A34 34 0 0 1 650 {Y + 34}Z" fill="{t["papel"]}" stroke="{c}" stroke-width="3.5" stroke-linejoin="round"/>')
    # puerta del teléfono: cerrada sin conexión, abierta con conexión
    p.poner(f'<path id="cerr" d="M410 {Y - 28}V{Y + 28}" stroke="{t["muro"]}" stroke-width="5" opacity="0"/>')
    p.puerta(410, Y + 32, 64, "rd", "abre")
    p.texto(436, 346, "Con conexión", 22, 700, clase="d on"); p.texto(436, 346, "Sin conexión", 22, 700, clase="d off")
    p.texto(428, 346, "Con conexión", 37, 700, clase="m on"); p.texto(428, 346, "Sin conexión", 37, 700, clase="m off")
    p.css.append(".off{opacity:0}")
    abre = 4.2
    p.cuadros("#cerr", total, [(0, "opacity:1"), (abre - .2, "opacity:1", SALE), (abre, "opacity:0"), (total - .3, "opacity:0"), (total, "opacity:1")])
    p.cuadros(".off", total, [(0, "opacity:1"), (abre - .3, "opacity:1", SALE), (abre, "opacity:0"), (total - .3, "opacity:0"), (total, "opacity:1")])
    p.cuadros(".abre", total, [(0, "opacity:0"), (abre - .2, "opacity:0", SALE), (abre + .1, "opacity:1"), (total - .3, "opacity:1"), (total, "opacity:0")])
    p.cuadros(".on", total, [(0, "opacity:0"), (abre - .1, "opacity:0", SALE), (abre + .2, "opacity:1"), (total - .3, "opacity:1"), (total, "opacity:0")])
    # el cambio
    p.poner(f'<g class="mov" id="ca"><circle r="20" fill="{t["punto"]}" fill-opacity=".14"/><circle r="10.5" fill="{t["punto"]}" stroke="{t["aro"]}" stroke-width="3"/></g>')
    T = lambda x: f"transform:translate({x:g}px,{Y}px)"
    p.css.append("#ca{opacity:0}")
    p.cuadros("#ca", total, [(0, T(110) + ";opacity:0"), (1.2, T(110) + ";opacity:0", SALE), (1.4, T(110) + ";opacity:1", MUEVE), (2.5, T(372) + ";opacity:1"), (abre + .1, T(372) + ";opacity:1", MUEVE),
                              (abre + 1.2, T(604) + ";opacity:1"), (abre + 1.7, T(604) + ";opacity:1", MUEVE), (abre + 2.9, T(927) + ";opacity:1", SALE), (abre + 3.2, T(927) + ";opacity:0"), (total, T(927) + ";opacity:0")])
    p.css.append("#nb{transform-box:fill-box;transform-origin:center}")
    p.cuadros("#nb", total, [(0, "transform:scale(1)"), (abre + 1.0, "transform:scale(1)", SALE), (abre + 1.3, "transform:scale(1.07)", SALE), (abre + 1.8, "transform:scale(1)"), (total, "transform:scale(1)")])
    p.css.append("@keyframes traza{from{stroke-dashoffset:1}}.muro{stroke-dasharray:1}.m1{animation:traza 1.3s " + MUEVE + " both}.m2{animation:traza 1.3s .2s " + MUEVE + " both}")
    p.escribir(377)


# ============================================================ botones
def boton(nombre, rotulo, lleno, tema):
    w = LETRAS[700].ancho(rotulo, 21) + 52
    p = Plano(f"boton-{nombre}", round(w), 52, rotulo, tema)
    t = p.t
    p.poner(f'<rect x="2" y="2" width="{round(w) - 4}" height="48" rx="6" fill="{t["tinta"] if lleno else "none"}" stroke="{t["tinta"]}" stroke-width="3"/>')
    p.texto(round(w) / 2, 33, rotulo, 21, 700, t["papel"] if lleno else "tinta", "medio")
    p.escribir()


if __name__ == "__main__":
    for tema in TEMAS:
        for figura in (portada, zonetask, ciclofinca, cine, indexa):
            figura(tema)
        boton("linkedin", "LinkedIn", True, tema)
        boton("proyectos", "Ver proyectos", False, tema)
        boton("pull-requests", "Mis pull requests", False, tema)
