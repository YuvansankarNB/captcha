from PIL import Image, ImageDraw, ImageFont
import random
import string

def generate_captcha(text=None):
    if not text:
        text = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
    image = Image.new('RGB', (150, 50), (255, 255, 255))
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype("arial.ttf", 36)
    draw.text((10, 5), text, font=font, fill=(0, 0, 0))
    image.save(f"static/captcha.png")
    return text
