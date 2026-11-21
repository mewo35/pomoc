import random  # importuje náhodné generování hodnot
import numpy as np  # importuje NumPy a zkrátí jeho název na np

from moviepy import ImageSequenceClip  # importuje třídu pro sestavení videa z obrázků
from PIL import Image, ImageDraw  # importuje nástroje pro vytvoření a kreslení obrázků

width, height = 1920, 1080  # nastaví rozlišení videa na Full HD
FPS = 60  # nastaví počet snímků za jednu sekundu
Duration = 4  # nastaví délku videa na čtyři sekundy
total_frames = FPS * Duration  # spočítá celkový počet snímků videa


def draw_base_logo():  # definuje funkci, která vytvoří základní logo
    """Nakreslí černobílé geometrické logo."""  # popíše účel funkce
    img = Image.new("RGB", (width, height), (10, 10, 12))  # vytvoří tmavé RGB pozadí
    draw = ImageDraw.Draw(img)  # vytvoří objekt, kterým se kreslí na obrázek

    cx, cy = width // 2, height // 2  # vypočítá střed obrázku
    radius = 240  # nastaví poloměr šestiúhelníku

    angles = np.linspace(0, 2 * np.pi, 7) + np.pi / 6  # vytvoří sedm úhlů pro uzavřený šestiúhelník
    hex_points = [  # začne vytvářet seznam bodů šestiúhelníku
        (cx + radius * np.cos(a), cy + radius * np.sin(a)) for a in angles  # spočítá souřadnice jednoho bodu
    ]
    draw.line(hex_points, fill=(255, 255, 255), width=22, joint="curve")  # nakreslí bílý obrys šestiúhelníku

    l_points = [  # vytvoří seznam bodů pro tvar písmene L
        (cx - 5, cy + 130),  # spodní levý bod vertikální části
        (cx - 5, cy - 130),  # horní levý bod vertikální části
        (cx + 85, cy - 130),  # horní pravý bod vodorovné části
        (cx + 85, cy + 5),  # pravý bod vodorovné části
        (cx - 5, cy + 5),  # spojovací bod vpravo od vertikály
    ]
    draw.line(l_points, fill=(245, 245, 245), width=22)  # nakreslí šedobílý tvar uvnitř šestiúhelníku

    return np.array(img)  # převede Pillow obrázek na NumPy pole


def apply_glitch(frame_arr, intensity):  # definuje funkci pro aplikaci glitch efektu
    """Aplikuje posun barevných kanálů, posun proužků a scanlines."""  # popíše účel funkce
    if intensity <= 0:  # pokud je intenzita nula nebo menší
        return frame_arr  # vrátí nezměněný snímek

    glitched = frame_arr.copy()  # vytvoří kopii snímku, aby se nezměnil původní
    h, w, _ = glitched.shape  # uloží výšku, šířku a počet barevních kanálů

    shift = int(25 * intensity * random.uniform(-1, 1))  # náhodně spočítá velikost posunu barev
    glitched[:, :, 0] = np.roll(glitched[:, :, 0], shift, axis=1)  # posune červený barevný kanál
    glitched[:, :, 2] = np.roll(glitched[:, :, 2], -shift, axis=1)  # posune modrý kanál opačně

    num_slices = int(12 * intensity)  # spočítá počet glitchovaných proužků
    for _ in range(num_slices):  # opakuje práci pro každý proužek
        y_start = random.randint(0, h - 40)  # náhodně zvolí svislou pozici proužku
        slice_h = random.randint(5, 35)  # náhodně zvolí výšku proužku
        x_offset = int(random.randint(-60, 60) * intensity)  # náhodně zvolí vodorovný posun proužku
        glitched[y_start : y_start + slice_h,] = np.roll(  # vybere a upraví jeden vodorovný proužek
            glitched[y_start : y_start + slice_h,], x_offset, axis=1  # posune prouděkovou část do nové pozice
        )

        glitched[::4, :, :] = (glitched[::4, :, :] * 0.7).astype(np.uint8)  # ztmaví každý čtvrtý řádek

    return glitched  # vrátí upravený obrázek


base_logo = draw_base_logo()  # jednou vytvoří základní logo
frames = []  # vytvoří prázdný seznam pro všechny snímky

for i in range(total_frames):  # projde každý snímek videa
    progress = i / total_frames  # vypočítá, kolik procent videa už uběhlo

    if progress < 0.65:  # při prvních 65 % videa použije silnější glitch
        intensity = random.choice([0.2, 0.8, 1.0]) if random.random() > 0.3 else 0.1  # náhodně zvolí silnější nebo slabší efekt
    elif progress < 0.85:  # při 65 až 85 % videa použije mírnější glitch
        intensity = 0.2 if random.random() > 0.7 else 0.0  # občas přidá mírný glitch, jinak snímek nechá čistý
    else:  # při posledních 15 % videa
        intensity = 0.0  # vypne glitch úplně

    frame = apply_glitch(base_logo, intensity)  # vytvoří jeden upravený snímek
    frames.append(frame)  # přidá snímek do seznamu

clip = ImageSequenceClip(frames, fps=FPS)  # spojí všechny snímky do videa
clip.write_videofile("linkin_park_glitch.mp4", codec="libx264")  # uloží video ve formátu H.264 MP4
print("saved linkin_park_glitch.mp4")  # vypíše název uloženého souboru