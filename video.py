from PIL import Image, ImageDraw
import numpy as np
import wave, sys

# Image Variables
RESOLUTION = (1920, 1080)
FRAME_RATE = 24
NO_OF_LINES = 40

# Recommended to be even integers
MAX_HEIGHT = 700
LINE_WIDTH = 10
LINE_MARGIN = 20

# Audio Constants
AUDIO_FILE = sys.argv[1]
AUDIO_OBJECT = wave.open(AUDIO_FILE, 'rb')
SAMPLE_RATE = AUDIO_OBJECT.getframerate()
LENGTH = AUDIO_OBJECT.getnframes()
SAMPLES_PER_FRAME = SAMPLE_RATE//FRAME_RATE

# Get Audio Peaks
AMPLITUDES = AUDIO_OBJECT.readframes(LENGTH)
SIGNAL_ARRAY = np.frombuffer(AMPLITUDES, dtype=np.int16)
MAX_VALUE = 32768  # probably hardcoded for 16-bit audio, may need changing (32768 is half of 2^16, so it would be the max value for an unsigned 16 bit integer)
l_channel = SIGNAL_ARRAY[0::2]
times = np.linspace(0, LENGTH/SAMPLE_RATE, num=LENGTH)

# VIDEO_LENGTH is measured in Frames
VIDEO_LENGTH = round((LENGTH / SAMPLE_RATE) * FRAME_RATE)

'''
def create_image():
	im = Image.new('RGBA', RESOLUTION)
	img = ImageDraw.Draw(im)
	for i in range(NO_OF_LINES):
		# Starts line at the screen's center
		line_x, line_y = [x//2 for x in RESOLUTION]
		line_spacing = LINE_MARGIN
		if i%2 == 0:
			# Flip Padding if it's an odd number
			line_spacing = -line_spacing

		line_x += i*line_spacing

		if i%2 == 1:
			# Hacked solution to make line spacing even
			line_x += line_spacing
		create_bar(img, line_x, line_y)
	return im
'''

def create_bar(img, x, y, height=1):
	# Creates Bar to be pasted on the Image
	# X and Y mark the bar's center
	half_width = LINE_WIDTH//2
	half_height = (MAX_HEIGHT*height)//2
	img.rounded_rectangle([(x-half_width, y-half_height), (x+half_width, y+half_height)], 5, fill='white')


# Image Sequence Creation
def create_video():
	for i in range(VIDEO_LENGTH):
		print(f'Frame {i} / {VIDEO_LENGTH}')
		image = create_frame(frame_num=i)
		image.save(f'frame{i}.png')

def create_frame(frame_num=48):
	im = Image.new('RGBA', RESOLUTION)
	img = ImageDraw.Draw(im)
	RIGHTMOST_LINE = RESOLUTION[0]//2 + (NO_OF_LINES-1)*(LINE_MARGIN)
	for i in range(NO_OF_LINES):
		'''
		# Starts line at the screen's center
		line_x, line_y = [x//2 for x in RESOLUTION]
		line_spacing = LINE_MARGIN
		if i%2 == 0:
			# Flip Padding if it's an odd number
			line_spacing = -line_spacing

		line_x += i*line_spacing

		if i%2 == 1:
			# Hacked solution to make line spacing even
			line_x += line_spacing

		# Get Bar Height
		frame_delay = i*SAMPLES_PER_FRAME
		bar_height = l_channel
		current_sample = (frame_num*SAMPLES_PER_FRAME)-frame_delay
		if i == 0: current_sample = 0
		'''

		# Starts line at right, and goes towards leftmost line
		line_x = RIGHTMOST_LINE
		line_y = RESOLUTION[1]//2
		line_x -= i*(LINE_MARGIN*2)

		# Get Bar Height
		frame_delay = i*SAMPLES_PER_FRAME
		bar_height = l_channel
		current_sample = (frame_num*SAMPLES_PER_FRAME)-frame_delay
		if current_sample < 1:
			current_sample = 1

		# Average out possible bar heights
		heights = []
		for x in range(SAMPLES_PER_FRAME):
			heights.append(get_bar_height(current_sample+x))
		bar_height = np.average(heights)

		# OPTIONAL: Gradient of bar heights (expands on the right-hand side)
		# bar_height = bar_height*(((40-i)/NO_OF_LINES)+1)

		create_bar(img, line_x, line_y, height=bar_height)
	return im

def get_bar_height(current_sample):
	try:
		sample_height = abs(l_channel[current_sample])
		if sample_height == 0:
			bar_height = 0
		else:
			bar_height = abs(l_channel[current_sample]/MAX_VALUE)
	except RuntimeError:
		bar_height = 0
	return bar_height

if __name__ == '__main__':
	#print(l_channel[5*SAMPLE_RATE:6*SAMPLE_RATE])
	create_video()
