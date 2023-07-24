from PIL import Image, ImageDraw, ImageFont
from glob import glob
import numpy as np

def chunking(spacing, divs):
    r'''Returns slices given the number of chunks and chunk sizes.

    Parameters
    ----------
    SPACING : float
        Size of each chunk.
    divs : list
        Number of chunks in each direction.

    Returns
    -------
    slices : list
        Contains lists of image slices corresponding to chunks
    '''

    slices = [[
    (int(i*spacing[0]), int((i+1)*spacing[0])),
    (int(j*spacing[1]), int((j+1)*spacing[1])),]
    for i in range(divs[0])
    for j in range(divs[1])]

    return slices

# CHANGE THESE

# PADDING: first affects x in both directions, so 2x, second affects y
NAME = r'D:\Ricky\Comp Sci\pattern extractor\x.JPG'
SPACING = np.array([30,30])
PADDING = np.array([0,0])

im = Image.open(NAME)
pixel_data = im.load()

width, height = im.size

center = SPACING//2

divs = np.array([im.size/SPACING], dtype=int).flatten()

colour_data = np.zeros(shape=divs, dtype=list)

for i in range(divs[0]):
    for j in range(divs[1]):

        pix = [pixel_data[x,y] 
                for x in range(SPACING[0]*i, SPACING[0]*(i+1))
                for y in range(SPACING[1]*j, SPACING[1]*(j+1))]
        
        colour_data[i,j] = tuple([int(x) for x in tuple(np.average(pix, 0, ))])

colour_data = colour_data.flatten()

scalar=20

template_im = Image.new("RGB", tuple(scalar*divs))
temp = Image.new("RGB", size=(scalar,scalar))
black_square = ImageDraw.Draw(temp)
black_square.rectangle(((0,0), tuple([scalar,scalar])), fill = (0,0,0))

s = chunking(spacing=[20,20], divs=divs)

for (slice,colour) in zip(s, colour_data):
    colour_square = ImageDraw.Draw(temp)
    colour_square.rectangle(((1,1),tuple([scalar,scalar])), fill = colour)
    template_im.paste(temp, (slice[0][0], slice[1][0]))

# template_im.show()

background = Image.new("RGB", tuple(scalar * (divs + 2 * PADDING)))

s2 = chunking(spacing=[20,20], divs = (divs + 2 * PADDING))
temp2 = Image.new("RGB", size=(scalar,scalar))
white_square = ImageDraw.Draw(temp2)
white_square.rectangle(((1,1), tuple([scalar,scalar])), fill=(255,255,255))

for slice in s2:
    background.paste(temp2, (slice[0][0], slice[1][0]))

blank = Image.new("RGB", tuple(scalar * (2 + divs + 2 * PADDING)))
text = ImageDraw.Draw(blank)

# font = ImageFont.truetype("Bobatime-Regular.ttf", 16)

labelsx = np.flip((np.arange(divs[0] + 2 * PADDING[0]) + 1))

labelsy = np.flip((np.arange(divs[1] + 2 * PADDING[1]) + 1))

# for i in range(divs[0]+ 2 * PADDING[0]):
#     text.text((int(scalar*i)+scalar, 0), str(labelsx[i]), font=font)
#     text.text((int(scalar*i)+scalar, blank.size[1]-scalar), str(labelsx[i]), font=font)

# for j in range(divs[1] + 2 * PADDING[1]):
#     text.text((0, int(scalar*j)+scalar,), str(labelsy[j]), font=font)
#     text.text((blank.size[0]-scalar, int(scalar*j)+scalar,), str(labelsy[j]), font=font)

for i in range(divs[0]+ 2 * PADDING[0]):
    text.text((int(scalar*i)+scalar, 0), str(labelsx[i]),)
    text.text((int(scalar*i)+scalar, blank.size[1]-scalar), str(labelsx[i]),)

for j in range(divs[1] + 2 * PADDING[1]):
    text.text((0, int(scalar*j)+scalar,), str(labelsy[j]),)
    text.text((blank.size[0]-scalar, int(scalar*j)+scalar,), str(labelsy[j]),)

blank.paste(background, (scalar,scalar))
blank.paste(template_im, (scalar * (1+PADDING[0]), scalar * (1+PADDING[1])))

blank.show()
blank.save(fr'{NAME}.png')

# draw = ImageDraw.Draw(im)
# for slice in s:
#     draw.rectangle(((slice[0][0], slice[0][1]), (slice[1][0], slice[1][1])), outline='black')

# im.show()