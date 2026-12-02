#!/usr/bin/env python3
"""PDF para imprimir de los reels de diciembre 2026 de Peachy Studio.

Por reel: hoja 1 = lista de tomas + escaleta (quien dirige) | hoja 2 = letra de corrido (quien habla).
Cada reel ocupa exactamente 2 páginas, así que nunca se mezclan dos reels en una hoja.
Para agregar un reel: añadir un diccionario a REELS y volver a correr este script.
"""
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (BaseDocTemplate, Flowable, Frame, KeepTogether, PageBreak,
                                PageTemplate, Paragraph, Spacer, Table, TableStyle)

ACTUALIZADO = "2 de diciembre de 2026"
SALIDA = Path(__file__).with_name("reels-peachy-diciembre-2026-IMPRIMIR.pdf")
NEGRO = colors.HexColor("#1F1F1F")
GRIS = colors.HexColor("#444444")
LINEA = colors.HexColor("#9A9A9A")
ENCABEZADO = colors.HexColor("#DADADA")
ACTUAL = {"reel": None}

base = dict(fontName="Helvetica", textColor=NEGRO, leading=14, fontSize=10)
S = {
    "h1": ParagraphStyle("h1", **{**base, "fontName": "Helvetica-Bold", "fontSize": 22, "leading": 26}),
    "h2": ParagraphStyle("h2", **{**base, "fontName": "Helvetica-Bold", "fontSize": 14, "leading": 18, "spaceBefore": 4, "spaceAfter": 5}),
    "h3": ParagraphStyle("h3", **{**base, "fontName": "Helvetica-Bold", "fontSize": 11, "leading": 14, "textColor": GRIS, "spaceBefore": 7, "spaceAfter": 3}),
    "small": ParagraphStyle("small", **{**base, "fontSize": 8.5, "leading": 11, "textColor": GRIS}),
    "cell": ParagraphStyle("cell", **{**base, "fontSize": 9, "leading": 11.5}),
    "head": ParagraphStyle("head", **{**base, "fontSize": 9, "leading": 11, "fontName": "Helvetica-Bold"}),
    "vozg": ParagraphStyle("vozg", **{**base, "fontName": "Helvetica-Bold", "fontSize": 19, "leading": 24}),
}


def P(txt, st="p"):
    return Paragraph(txt, S[st])


def tabla(filas, anchos, pad=3):
    data = []
    for i, fila in enumerate(filas):
        data.append([Paragraph(c, S["head" if i == 0 else "cell"]) if isinstance(c, str) else c for c in fila])
    t = Table(data, colWidths=anchos, repeatRows=1)
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), pad), ("BOTTOMPADDING", (0, 0), (-1, -1), pad),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, LINEA),
        ("BACKGROUND", (0, 0), (-1, 0), ENCABEZADO),
    ]))
    return t


class MarcaReel(Flowable):
    def __init__(self, r):
        super().__init__()
        self.r = r

    def wrap(self, aw, ah):
        return 0, 0

    def draw(self):
        a = ACTUAL["reel"]
        if a and a[0] == self.r["num"]:
            return
        ACTUAL["reel"] = (self.r["num"], self.r["titulo"], self.canv.getPageNumber())


def pie_y_cabecera(canvas, doc):
    canvas.saveState()
    w, h = letter
    r = ACTUAL["reel"]
    canvas.setStrokeColor(NEGRO)
    canvas.setLineWidth(0.8)
    canvas.line(0.6 * inch, h - 0.42 * inch, w - 0.6 * inch, h - 0.42 * inch)
    canvas.setFillColor(NEGRO)
    canvas.setFont("Helvetica-Bold", 9)
    canvas.drawString(0.6 * inch, h - 0.28 * inch, "PEACHY STUDIO  |  Reels de diciembre 2026")
    if r:
        canvas.drawRightString(w - 0.6 * inch, h - 0.28 * inch, f"REEL {r[0]}  -  {r[1]}")
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(GRIS)
    canvas.drawString(0.6 * inch, 0.4 * inch, f"Actualizado: {ACTUALIZADO}")
    if r:
        canvas.drawRightString(w - 0.6 * inch, 0.4 * inch, f"Reel {r[0]}  |  Hoja {doc.page - r[2] + 1}")
    canvas.restoreState()


# ------------------------------------------------------------------ datos
REELS = [
    {
        "num": 1,
        "titulo": "5 consejos para cuidar tus uñas",
        "duracion": "35 s",
        "escenas": [
            ("1", "0-5 s", "Macro de una mano con uñas bonitas girando bajo la luz.",
             "«¿Tus uñas no duran? Estos son 5 consejos para cuidar tus uñas.»",
             "<b>¿TUS UÑAS NO DURAN?</b><br/>5 CONSEJOS PARA CUIDARLAS",
             "Cercana y juguetona, como tu amiga que sabe de uñas."),
            ("2", "5-10 s", "La mano toma un abrelatas o una llave en lugar de usar la uña.",
             "«Uno: no uses tus uñas de herramienta.»",
             "<b>1</b>  NO LAS USES DE HERRAMIENTA",
             "Con una sonrisa, sin regañar."),
            ("3", "10-15 s", "Macro: gota de aceite sobre la cutícula, se masajea.",
             "«Dos: hidrata tus cutículas con aceite, todos los días.»",
             "<b>2</b>  HIDRATA TUS CUTÍCULAS",
             "Suave, como un consejo de cariño."),
            ("4", "15-20 s", "Manos con guantes lavando un plato.",
             "«Tres: usa guantes para lavar trastes y limpiar.»",
             "<b>3</b>  USA GUANTES",
             "Práctica y cercana."),
            ("5", "20-25 s", "La nail artist retira el gel con cuidado.",
             "«Cuatro: no te levantes ni te arranques el gel. Para quitarlo, ven a tu retiro.»",
             "<b>4</b>  NO TE LEVANTES EL GEL",
             "Firme pero amable: lo dice por cuidar tu uña."),
            ("6", "25-30 s", "Agenda o calendario con una fecha marcada.",
             "«Cinco: agenda tu retoque a tiempo.»",
             "<b>5</b>  AGENDA TU RETOQUE A TIEMPO",
             "Segura, como recordatorio de amiga."),
            ("7", "30-35 s", "Uñas terminadas bajo la luz y logo.",
             "«Hazte las uñas. Cuídate la uña. Agenda por DM o WhatsApp y pide tu tarjeta de sellos.»",
             "<b>HAZTE LAS UÑAS. CUÍDATE LA UÑA.</b><br/>228 848 5375 · PIDE TU TARJETA",
             "Cálida. Baja un poco el tono al terminar."),
        ],
        "tomas": [
            ("1", "Mesa o ventana", "Macro de manos con uñas bonitas, girando bajo la luz.", "4-5 s", "Giro lento", "3"),
            ("2", "Cocina o mesa", "Mano que toma un abrelatas o una llave (no la uña).", "4 s", "Fija", "2"),
            ("3", "Estudio", "Gota de aceite en la cutícula y masaje suave.", "4 s", "Macro, casi fija", "3"),
            ("4", "Lavabo", "Manos con guantes lavando un plato.", "4 s", "Fija", "2"),
            ("5", "Estudio", "Nail artist retirando el gel con cuidado.", "4-5 s", "Macro", "2"),
            ("6", "Estudio", "Agenda o calendario con una fecha marcada.", "4 s", "Fija", "2"),
            ("7", "Estudio", "Uñas terminadas bajo la luz y el logo.", "5 s", "Giro lento", "2"),
            ("8", "Voz (voz en off)", "Letra completa, leída 3 veces con calma.", "-", "En un cuarto sin eco", "3"),
        ],
    },
    {
        "num": 2,
        "titulo": "Tu tarjeta Peachy y cómo ganar sellos",
        "duracion": "32 s",
        "escenas": [
            ("1", "0-3 s", "La tarjeta de cliente frecuente en mano, con destellos.",
             "«¿Ya tienes tu tarjeta Peachy?»",
             "<b>TU TARJETA PEACHY</b>",
             "Juguetona y con sonrisa."),
            ("2", "3-7 s", "Se estampa un sello en la tarjeta.",
             "«Cada visita suma sellos, y los sellos se cambian por regalitos.»",
             "<b>CADA VISITA SUMA</b>",
             "Cercana, con calidez."),
            ("3", "7-11 s", "Se ven los regalitos: dulce, polish y efecto [confirmar cuántos sellos pide cada uno].",
             "«Dulce, polish o efecto, gratis.»",
             "<b>DULCE · POLISH · EFECTO GRATIS</b>",
             "Con emoción, como quien comparte un secreto."),
            ("4", "11-14 s", "Se estampa un sello. La mano sostiene la tarjeta.",
             "«Y así ganas sellos. Uno: cada visita.»",
             "<b>1 SELLO</b>  POR VISITA",
             "Claro y ligero."),
            ("5", "14-17 s", "Una historia de Instagram en el celular, con el estudio etiquetado.",
             "«Dos: sube una historia y etiquétanos.»",
             "<b>1 SELLO</b>  HISTORIA ETIQUETÁNDONOS",
             "Mismo ritmo."),
            ("6", "17-20 s", "Pantalla con la reseña de Google.",
             "«Tres: deja tu reseña en Google.»",
             "<b>1 SELLO</b>  RESEÑA EN GOOGLE",
             "Mismo ritmo."),
            ("7", "20-24 s", "Dos amigas llegan al estudio, riendo.",
             "«Cuatro: trae a una clienta, y son dos sellos.»",
             "<b>2 SELLOS</b>  TRAES A UNA CLIENTA",
             "Con sonrisa."),
            ("8", "24-28 s", "Calendario con un pastelito sobre una fecha.",
             "«Cinco: agenda el día de tu cumpleaños, y otros dos.»",
             "<b>2 SELLOS</b>  CUMPLEAÑOS",
             "Cálida, como un detalle."),
            ("9", "28-32 s", "Logo y la tarjeta.",
             "«Pídela en tu próxima cita. Agenda por DM o WhatsApp.»",
             "<b>PÍDELA EN TU PRÓXIMA CITA</b><br/>228 848 5375",
             "Cierre amable. Baja un poco el tono."),
        ],
        "tomas": [
            ("1", "Mesa", "La tarjeta en mano, con destellos (macro).", "4-5 s", "Giro lento", "3"),
            ("2", "Mesa", "Se estampa un sello en la tarjeta.", "4 s", "Macro, fija", "3"),
            ("3", "Mesa", "Los regalitos a cuadro (dulce, polish, efecto).", "4 s", "Fija", "2"),
            ("4", "Celular", "Una historia de Instagram con el estudio etiquetado.", "4 s", "Fija", "2"),
            ("5", "Celular", "Pantalla de la reseña de Google.", "4 s", "Fija", "2"),
            ("6", "Entrada", "Dos amigas llegando, riendo.", "4-5 s", "Seguimiento", "2"),
            ("7", "Mesa", "Calendario con pastelito sobre una fecha.", "4 s", "Fija", "2"),
            ("8", "Estudio", "Logo y la tarjeta.", "5 s", "Fija", "2"),
            ("9", "Voz (voz en off)", "Letra completa, leída 3 veces con calma.", "-", "En un cuarto sin eco", "3"),
        ],
    },
]


# ------------------------------------------------------------------ páginas
def seccion_tomas(r):
    filas = [["#", "Lugar", "Qué grabar", "Duración", "Movimiento", "Tomas"]]
    filas += [list(f) for f in r["tomas"]]
    return [P("Lista de tomas", "h2"),
            tabla(filas, [0.4 * inch, 1.3 * inch, 2.45 * inch, 0.75 * inch, 1.4 * inch, 0.6 * inch])]


def seccion_escaleta(r):
    filas = [["#", "Tiempo", "Qué se ve", "Qué dice", "Texto en pantalla"]]
    for n, t, img, voz, txt, _nota in r["escenas"]:
        filas.append([f"<b>{n}</b>", t, img, f"<b>{voz}</b>", txt])
    return [Spacer(1, 4), P("Escaleta del guion", "h2"),
            tabla(filas, [0.3 * inch, 0.65 * inch, 2.0 * inch, 2.1 * inch, 1.95 * inch])]


def seccion_letra(r):
    s = [P(f"Reel {r['num']}  -  Letra de corrido", "h1"), Spacer(1, 4),
         P("Lo que se dice, en orden. Cada línea es una escena; la pausa corta entre líneas es el corte de imagen.", "small"),
         Spacer(1, 6)]
    for n, t, _img, voz, _txt, nota in r["escenas"]:
        s.append(KeepTogether([
            Paragraph(f"<b>Escena {n}</b>  <font size='9'>({t})</font>", S["h3"]),
            Paragraph(voz, S["vozg"]),
            Paragraph(f"<i>Cómo decirlo: {nota}</i>", S["small"]),
            Spacer(1, 3),
        ]))
    return s


def construir(salida=SALIDA, reels=None):
    reels = reels or REELS
    doc = BaseDocTemplate(str(salida), pagesize=letter, leftMargin=0.6 * inch, rightMargin=0.6 * inch,
                          topMargin=0.65 * inch, bottomMargin=0.7 * inch,
                          title="Peachy Studio - Reels de diciembre 2026 (para imprimir)", author="Medusssa Studio")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")
    doc.addPageTemplates([PageTemplate(id="p", frames=[frame], onPageEnd=pie_y_cabecera)])
    historia = []
    ACTUAL["reel"] = None
    for i, r in enumerate(reels):
        if i:
            historia.append(PageBreak())
        historia += [MarcaReel(r), P(f"Reel {r['num']}  -  {r['titulo']}  ({r['duracion']})", "h1"), Spacer(1, 2)]
        historia += seccion_tomas(r) + seccion_escaleta(r)
        historia += [PageBreak(), MarcaReel(r)] + seccion_letra(r)
    doc.build(historia)
    print("PDF escrito en", salida)


if __name__ == "__main__":
    construir()
