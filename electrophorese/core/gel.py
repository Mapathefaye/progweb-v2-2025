from PIL import Image, ImageDraw, ImageFont
import os

def generate_gel_image(fragments: list[int], filename: str, width=400, height=600, sequence_name="sequence.gb"):
    print(" Fragments reçus pour le gel :", fragments)
    # Crée une image blanche
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)

    # Échelle des tailles (en pb)
    ladder = [10000, 8000, 6000, 5000, 4000, 3500, 3000, 2500, 2000, 1500, 1000, 750, 500, 250]
    max_bp = max(ladder + fragments)

    # Fonte (optionnel : dépend de ton système)
    try:
        font = ImageFont.truetype("Arial.ttf", 12)
    except:
        font = ImageFont.load_default()

    # Dessine la ladder à gauche
    for bp in ladder:
        y = int(height - (bp / max_bp) * (height - 60)) + 30
        draw.line([(30, y), (80, y)], fill="black", width=1)
        draw.text((5, y - 6), str(bp), font=font, fill="black")

    # Dessine les fragments à droite
    lane_x_start = 120
    lane_x_end = 300
    for frag in fragments:
        y = int(height - (frag / max_bp) * (height - 60)) + 30
        draw.rectangle([(lane_x_start, y), (lane_x_end, y + 4)], fill="black")
        draw.text((lane_x_end + 5, y - 6), str(frag), font=font, fill="black")

    # Affiche le nom de la séquence en bas
    draw.text((lane_x_start, height - 25), sequence_name, font=font, fill="gray")

    # Sauvegarde
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    img.save(filename)
