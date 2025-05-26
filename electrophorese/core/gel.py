from PIL import Image, ImageDraw, ImageFont
import os

def generate_gel_image(fragments: list[int], filename: str, width=400, height=600, sequence_name="sequence.gb", sequence_length=0):
    print("🧬 Fragments reçus :", fragments)

    # Fond du gel : noir
    img = Image.new("RGB", (width, height), "black")
    draw = ImageDraw.Draw(img)

    # Échelle (ladder) et fragments en bp
    ladder = [10000, 8000, 6000, 5000, 4000, 3000, 2000, 1500, 1000, 750, 500, 250, 100]
    max_bp = max(ladder + fragments)

    # Fonte pour texte
    try:
        font = ImageFont.truetype("Arial.ttf", 12)
    except:
        font = ImageFont.load_default()

    # Ladder (échelle) sur la colonne de gauche
    ladder_x = 60
    for bp in ladder:
        y = int(height - (bp / max_bp) * (height - 100)) + 40
        draw.rectangle([(ladder_x - 15, y), (ladder_x + 15, y + 4)], fill="white")
        draw.text((5, y - 6), f"{bp}", font=font, fill="white")

    # Bandes des fragments dans le "puits" central
    lane_x_start = 180
    lane_x_end = 320

    gel_top = 50
    gel_bottom = height - 100

    for frag in fragments:
        y = int(gel_top + (1 - frag / max_bp) * (gel_bottom - gel_top))
        print(f"→ Bande {frag} bp à Y={y}")
        band_width = 4 if frag < 500 else 6 if frag < 1500 else 8
        band_color = (160, 255, 160)
        x_center = (lane_x_start + lane_x_end) // 2
        draw.rectangle([(x_center - band_width, y), (x_center + band_width, y + 8)], fill=band_color)
        draw.text((lane_x_end + 10, y - 5), f"{frag}", font=font, fill="white")


    # Titre en bas
    full_name = f"Séquence : {sequence_name} ({sequence_length} bp)"
    draw.text((lane_x_start, height - 30), full_name, font=font, fill="gray")


    # Sauvegarde
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    img.save(filename)
