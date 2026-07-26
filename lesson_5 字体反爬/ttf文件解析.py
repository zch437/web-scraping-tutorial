from fontTools.ttLib import TTFont
font = TTFont('58.ttf')
camp = font.getBestCmap()
for key in camp.keys():
    print(chr( key))
from PIL import Image, ImageDraw, ImageFont
image = Image.new('RGB', (512, 512), "white")
