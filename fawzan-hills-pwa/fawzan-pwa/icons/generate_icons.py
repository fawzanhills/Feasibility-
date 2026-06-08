from PIL import Image, ImageDraw, ImageFont
import os

sizes = [72, 96, 128, 144, 152, 192, 384, 512]

for size in sizes:
    img = Image.new('RGB', (size, size), color=(74, 50, 40))  # dark mud
    draw = ImageDraw.Draw(img)
    
    # Orange circle background
    pad = size * 0.12
    draw.ellipse([pad, pad, size-pad, size-pad], fill=(203, 57, 23))
    
    # "F" letter in white
    font_size = int(size * 0.45)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
    except:
        font = ImageFont.load_default()
    
    bbox = draw.textbbox((0, 0), "F", font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    x = (size - tw) / 2 - bbox[0]
    y = (size - th) / 2 - bbox[1]
    draw.text((x, y), "F", fill=(255, 255, 255), font=font)
    
    img.save(f'/home/claude/fawzan-pwa/icons/icon-{size}.png')
    print(f"Created icon-{size}.png")

print("All icons created!")
