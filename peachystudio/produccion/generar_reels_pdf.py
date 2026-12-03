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

ACTUALIZADO = "3 de diciembre de 2026"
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


def _tomas(escenas, extras):
    """Arma la lista de tomas a partir de la escaleta: duración sale del tiempo de cada escena."""
    filas = []
    for (n, t, img, _v, _x, _n), (lugar, mov) in zip(escenas, extras):
        a, b = [int(x) for x in t.replace(" s", "").split("-")]
        filas.append((n, lugar, img, f"{b - a} s", mov, "2"))
    filas.append((str(len(escenas) + 1), "Voz (voz en off)", "Letra completa, leída 3 veces con calma.", "-",
                  "En un cuarto sin eco", "3"))
    return filas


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


# ---- Reels 3 a 10 (propuestos 3-dic-2026, pendientes de aprobar por Peachy) ----
_E3 = [
    ("1", "0-2 s", "Macro de una uña con gel de color, aún sin efecto.",
     "«Ojo de gato en 15 segundos.»", "<b>OJO DE GATO EN 15 SEGUNDOS</b>", "Rápida y con emoción."),
    ("2", "2-5 s", "Pincel aplicando el gel de color sobre la uña.",
     "«Uno: tu color base.»", "<b>1</b>  TU COLOR BASE", "Ligera, sin prisa."),
    ("3", "5-8 s", "El imán se acerca y el brillo se mueve sobre la uña (macro).",
     "«Dos: el imán. Aquí aparece la magia.»", "<b>2</b>  EL IMÁN", "Con asombro, bajito."),
    ("4", "8-11 s", "La mano dentro de la lámpara, la luz encendida.",
     "«Tres: a la lámpara, sin moverlo.»", "<b>3</b>  A LA LÁMPARA", "Tranquila."),
    ("5", "11-13 s", "Se sella la uña con brillo.",
     "«Cuatro: sellamos, y listo.»", "<b>4</b>  SELLAMOS", "Con satisfacción."),
    ("6", "13-15 s", "Uñas terminadas girando bajo la luz, con el logo.",
     "«Hazte las uñas. Cuídate la uña.»", "<b>HAZTE LAS UÑAS. CUÍDATE LA UÑA.</b><br/>228 848 5375",
     "Cálida. Baja el tono al terminar."),
]
_E4 = [
    ("1", "0-3 s", "Tres manos con francesas distintas, de lejos, en abanico.",
     "«Tres francesas para esta Navidad.»", "<b>3 FRANCESAS NAVIDEÑAS</b>", "Juguetona, con gancho."),
    ("2", "3-9 s", "Macro de francesa roja, giro lento.",
     "«Uno: la francesa roja, la clásica de diciembre.»", "<b>1</b>  FRANCESA ROJA", "Cercana."),
    ("3", "9-15 s", "Macro de francesa verde con un toque dorado en la punta.",
     "«Dos: la francesa verde con un toque dorado.»", "<b>2</b>  FRANCESA VERDE Y DORADO", "Con ilusión."),
    ("4", "15-21 s", "Macro de francesa blanca con copitos de nieve dibujados.",
     "«Tres: la francesa blanca con copitos de nieve.»", "<b>3</b>  FRANCESA CON COPITOS", "Suave, como un detalle."),
    ("5", "21-26 s", "Las tres manos juntas, una al lado de la otra.",
     "«¿Cuál te hace falta? Dime en los comentarios.»", "<b>¿CUÁL ERES TÚ?</b>  1 · 2 · 3",
     "Preguntando de verdad, con sonrisa."),
    ("6", "26-30 s", "Logo y las manos terminadas.",
     "«Agenda por DM o WhatsApp y consiéntete.»", "<b>AGENDA TU CITA</b><br/>228 848 5375", "Cierre amable."),
]
_E5 = [
    ("1", "0-3 s", "Macro de uña con degradado vino a dorado bajo la luz.",
     "«Vino y dorado: el degradado de tus cenas.»", "<b>VINO + DORADO</b><br/>EL DEGRADADO DE DICIEMBRE", "Elegante, con calma."),
    ("2", "3-8 s", "El pincel difumina el vino sobre la base (macro).",
     "«Empezamos con el vino, bien suave.»", "<b>1</b>  EL VINO", "Pausada."),
    ("3", "8-13 s", "Se difumina el dorado hacia la punta.",
     "«Luego el dorado, que se mezcla poco a poco.»", "<b>2</b>  EL DORADO", "Con gusto."),
    ("4", "13-18 s", "Sellado y brillo, mano girando bajo la luz.",
     "«Sellamos, y brilla con cualquier luz.»", "<b>3</b>  SELLAMOS Y BRILLA", "Con satisfacción."),
    ("5", "18-22 s", "Mano sosteniendo una copa, uñas a cuadro.",
     "«Perfectas para tu brindis.»", "<b>PARA TU BRINDIS</b>", "Juguetona."),
    ("6", "22-25 s", "Logo y uñas terminadas.",
     "«Hazte las uñas. Cuídate la uña. Agenda por DM o WhatsApp.»", "<b>HAZTE LAS UÑAS. CUÍDATE LA UÑA.</b><br/>228 848 5375",
     "Cálida. Baja el tono."),
]
_E6 = [
    ("1", "0-3 s", "Dos manos lado a lado: una milky y una con glitter.",
     "«Milky o glitter: ¿cuál eres tú?»", "<b>MILKY O GLITTER</b><br/>¿CUÁL ERES TÚ?", "Retadora y divertida."),
    ("2", "3-8 s", "Macro de uñas milky, tono lechoso y limpio.",
     "«Milky: suave, limpio y elegante sin esfuerzo.»", "<b>MILKY</b>  SUAVE Y ELEGANTE", "Tranquila, casi susurrando."),
    ("3", "8-13 s", "Macro de uñas con glitter que brilla al girar la mano.",
     "«Glitter: brillo para que te vean llegar.»", "<b>GLITTER</b>  BRILLO QUE SE NOTA", "Con energía."),
    ("4", "13-19 s", "Una mano con milky y solo una uña con glitter.",
     "«¿Y si te quedas con las dos? Milky con una uña de glitter.»", "<b>O LAS DOS:</b>  MILKY + 1 UÑA GLITTER", "Con picardía, sin pasarse."),
    ("5", "19-23 s", "Las dos manos otra vez lado a lado.",
     "«Dime en los comentarios: milky o glitter.»", "<b>MILKY  ·  GLITTER  ·  LAS DOS</b>", "Invitando."),
    ("6", "23-26 s", "Logo y las manos.",
     "«Agenda por DM o WhatsApp y consiéntete.»", "<b>AGENDA TU CITA</b><br/>228 848 5375", "Cierre amable."),
]
_E7 = [
    ("1", "0-3 s", "Macro de uña con copo de nieve ya dibujado.",
     "«Copos de nieve en tus uñas.»", "<b>COPOS DE NIEVE EN TUS UÑAS</b>", "Suave y con asombro."),
    ("2", "3-8 s", "Base azul o blanca recién aplicada.",
     "«Primero, una base como cielo de invierno.»", "<b>1</b>  LA BASE", "Tranquila."),
    ("3", "8-15 s", "Pincel fino dibujando las líneas de un copo (macro).",
     "«Después, con un pincel finito, cada copo.»", "<b>2</b>  EL COPO", "Pausada, con cuidado."),
    ("4", "15-20 s", "Se agregan puntitos de detalle alrededor.",
     "«Y unos puntitos de nieve alrededor.»", "<b>3</b>  PUNTITOS DE NIEVE", "Con ternura."),
    ("5", "20-24 s", "Sellado y brillo, mano girando bajo la luz.",
     "«Sellamos, y a brillar.»", "<b>4</b>  SELLAMOS", "Con satisfacción."),
    ("6", "24-28 s", "Logo y uñas terminadas.",
     "«Hazte las uñas. Cuídate la uña. Agenda por DM o WhatsApp.»", "<b>HAZTE LAS UÑAS. CUÍDATE LA UÑA.</b><br/>228 848 5375",
     "Cálida. Baja el tono."),
]
_E8 = [
    ("1", "0-4 s", "La puerta del estudio abriéndose y alguien entrando.",
     "«Así es una cita en Peachy, de principio a fin.»", "<b>TU CITA EN PEACHY</b><br/>DE PRINCIPIO A FIN", "Cercana, con bienvenida."),
    ("2", "4-9 s", "Una clienta hojeando diseños en el celular o en un catálogo.",
     "«Primero, eliges tu diseño y lo platicamos juntas.»", "<b>1</b>  ELIGES TU DISEÑO", "Amable."),
    ("3", "9-15 s", "Macro: preparación de la uña, cutícula y limado, con cuidado.",
     "«Después, preparamos tu uña con mucho cuidado.»", "<b>2</b>  PREPARAMOS TU UÑA", "Cuidadosa, como lo que haces."),
    ("4", "15-22 s", "Pincel aplicando el color sobre la uña.",
     "«Aplicamos tu color con calma.»", "<b>3</b>  TU COLOR", "Sin prisa."),
    ("5", "22-28 s", "Detalles con pincel fino o piedritas, macro.",
     "«Le damos tus detallitos.»", "<b>4</b>  TUS DETALLES", "Con cariño."),
    ("6", "28-34 s", "La clienta mirándose las uñas terminadas, sonriendo.",
     "«Y sales con las uñas que querías.»", "<b>5</b>  SALES CON TUS UÑAS", "Con sonrisa, es el momento bonito."),
    ("7", "34-38 s", "Logo y la mano terminada.",
     "«Hazte las uñas. Cuídate la uña. Agenda por DM o WhatsApp.»", "<b>HAZTE LAS UÑAS. CUÍDATE LA UÑA.</b><br/>228 848 5375",
     "Cálida. Baja el tono."),
]
_E9 = [
    ("1", "0-3 s", "Mesa navideña de fondo, una mano con uñas a cuadro.",
     "«¿Qué uñas llevas a tu cena de Navidad?»", "<b>TUS UÑAS PARA LA CENA DE NAVIDAD</b>", "Curiosa, con sonrisa."),
    ("2", "3-9 s", "Macro de uñas nude con un toque dorado.",
     "«Para la cena en familia: nude con un toque dorado.»", "<b>1</b>  NUDE + DORADO", "Cálida."),
    ("3", "9-15 s", "Macro de uñas rojo vino con brillo, una mano con copa.",
     "«Para el brindis: rojo vino con brillo.»", "<b>2</b>  ROJO VINO", "Elegante."),
    ("4", "15-21 s", "Macro de uñas con glitter plateado.",
     "«Para la fiesta: glitter plateado, que se note que llegaste.»", "<b>3</b>  GLITTER PLATEADO", "Con energía."),
    ("5", "21-26 s", "Los tres looks en tres manos.",
     "«¿Cuál es tu cena? Dímelo en los comentarios.»", "<b>¿CUÁL ES TU CENA?</b>", "Invitando."),
    ("6", "26-30 s", "Calendario con fechas marcadas y el logo.",
     "«Agenda tu cita antes de tu cena, por DM o WhatsApp.»", "<b>AGENDA ANTES DE TU CENA</b><br/>228 848 5375", "Cierre amable."),
]
_E10 = [
    ("1", "0-3 s", "El estudio vacío, luz cálida, la mesa lista.",
     "«Así preparamos tu estación antes de que llegues.»", "<b>ASÍ PREPARAMOS TU ESTACIÓN</b>", "Cercana, como mostrando tu casa."),
    ("2", "3-8 s", "Una mano limpiando la mesa con cuidado. [confirmar con Peachy cómo limpian]",
     "«Primero, dejamos la mesa limpia.»", "<b>1</b>  MESA LIMPIA", "Tranquila."),
    ("3", "8-13 s", "Herramientas ordenadas sobre una toalla limpia. [confirmar con Peachy cómo las preparan]",
     "«Tus herramientas, listas y ordenadas.»", "<b>2</b>  HERRAMIENTAS LISTAS", "Segura."),
    ("4", "13-18 s", "Colores y lámpara listos, la lámpara se enciende.",
     "«Tus colores y la lámpara, listos.»", "<b>3</b>  COLORES Y LÁMPARA", "Con ilusión."),
    ("5", "18-22 s", "Una silla vacía con una luz bonita, esperando.",
     "«Y tu lugar, esperándote.»", "<b>4</b>  TU LUGAR", "Cálida."),
    ("6", "22-26 s", "Logo y el estudio.",
     "«Cuidarte la uña empieza antes de que llegues. Agenda por DM o WhatsApp.»", "<b>AGENDA TU CITA</b><br/>228 848 5375",
     "Cierre amable. Baja el tono."),
]

REELS += [
    {"num": 3, "titulo": "Ojo de gato en 15 segundos", "duracion": "15 s", "escenas": _E3,
     "tomas": _tomas(_E3, [("Mesa", "Macro, fija"), ("Mesa", "Macro"), ("Mesa", "Macro, fija"),
                           ("Lámpara", "Fija"), ("Mesa", "Macro"), ("Estudio", "Giro lento")])},
    {"num": 4, "titulo": "3 francesas navideñas", "duracion": "30 s", "escenas": _E4,
     "tomas": _tomas(_E4, [("Mesa", "Abanico, fija"), ("Mesa", "Giro lento"), ("Mesa", "Giro lento"),
                           ("Mesa", "Giro lento"), ("Mesa", "Fija"), ("Estudio", "Fija")])},
    {"num": 5, "titulo": "Degradado vino y dorado", "duracion": "25 s", "escenas": _E5,
     "tomas": _tomas(_E5, [("Ventana", "Giro lento"), ("Mesa", "Macro"), ("Mesa", "Macro"),
                           ("Ventana", "Giro lento"), ("Mesa", "Fija"), ("Estudio", "Fija")])},
    {"num": 6, "titulo": "Milky vs. glitter", "duracion": "26 s", "escenas": _E6,
     "tomas": _tomas(_E6, [("Mesa", "Fija"), ("Mesa", "Macro"), ("Ventana", "Giro lento"),
                           ("Mesa", "Giro lento"), ("Mesa", "Fija"), ("Estudio", "Fija")])},
    {"num": 7, "titulo": "Copos de nieve", "duracion": "28 s", "escenas": _E7,
     "tomas": _tomas(_E7, [("Mesa", "Macro"), ("Mesa", "Macro, fija"), ("Mesa", "Macro"),
                           ("Mesa", "Macro"), ("Ventana", "Giro lento"), ("Estudio", "Fija")])},
    {"num": 8, "titulo": "Tu cita de principio a fin", "duracion": "38 s", "escenas": _E8,
     "tomas": _tomas(_E8, [("Entrada", "Seguimiento"), ("Mesa", "Fija"), ("Mesa", "Macro"),
                           ("Mesa", "Macro"), ("Mesa", "Macro"), ("Mesa", "Fija"), ("Estudio", "Fija")])},
    {"num": 9, "titulo": "Uñas para tu cena de Navidad", "duracion": "30 s", "escenas": _E9,
     "tomas": _tomas(_E9, [("Mesa navideña", "Fija"), ("Mesa", "Giro lento"), ("Mesa", "Giro lento"),
                           ("Mesa", "Giro lento"), ("Mesa", "Fija"), ("Estudio", "Fija")])},
    {"num": 10, "titulo": "Así preparamos tu estación", "duracion": "26 s", "escenas": _E10,
     "tomas": _tomas(_E10, [("Estudio", "Panorámica lenta"), ("Mesa", "Fija"), ("Mesa", "Fija"),
                            ("Mesa", "Fija"), ("Estudio", "Fija"), ("Estudio", "Fija")])},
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


ELEGIDOS = (1, 2, 10)  # los que Peachy aprobó (3-dic-2026)

if __name__ == "__main__":
    construir()
    construir(SALIDA.with_name("reels-peachy-ELEGIDOS-1-2-10-IMPRIMIR.pdf"),
              [r for r in REELS if r["num"] in ELEGIDOS])
