# From https://share.google/aimode/ckRFsNgSlLcNlP32R 
# Example Wiring (SPI0)
# 
# You can connect the display's 8 pins to the Pico like this:
# 
# Display Pin	Function	Raspberry Pi Pico Pin	Notes
# VCC	Power	3V3 (OUT) (Pin 36)	Do not use 5V (VBUS) unless jumper J1 is open
# GND	Ground	GND (Pin 38)	Any GND pin works
# CS	Chip Select	GP17 (Pin 22)	SPI0 CSn
# RESET	Reset	GP20 (Pin 26)	Any standard GPIO pin works
# A0	Data/Command (DC)	GP16 (Pin 21)	Any standard GPIO pin works
# SDA	Data In (MOSI)	GP19 (Pin 25)	SPI0 TX
# SCK	Clock	GP18 (Pin 24)	SPI0 SCK
# LED	Backlight	3V3 (OUT) (Pin 36)	Connect to a GPIO pin if you want PWM dimming
# 
# 
# Important Hardware Note (J1 Jumper)
# 
# • Look at the small J1 solder jumper near the GND and CS pins on your board.
# • In your photo, J1 is bridged with solder.
#   This bypasses the onboard 3.3V voltage regulator so the display
#   runs directly off a 3.3V supply—which is ideal for the Pico.
#   Make sure you power VCC from the Pico's 3V3 pin, not the 5V VBUS pin.

from machine import SPI, Pin
from ST7735 import TFT, TFTColor
import time
from sysfont import sysfont
print("running dispay test")
# Initialize SPI0 (SCK=GP18, MOSI=GP19)
spi = SPI(0, baudrate=20000000, polarity=0, phase=0, sck=Pin(18), mosi=Pin(19))

# Initialize TFT(spi, aDC, aReset, aCS)
#TFT stands for thin film transistor
tft = TFT(spi, 16, 20, 17)
tft.initr()
tft.rgb(True)

# Fill screen black and draw a test box & text
tft.fill(TFT.BLACK)
tft.rect((0, 0), (128, 128), TFT.GREEN)
tft.fillrect((20, 20), (88, 40), TFT.BLUE)
tft.text((28, 36), "Pico Ready!", TFT.WHITE,sysfont, 1)
# tft.line((x_start, y_start), (x_end, y_end), color)
tft.line((0, 0), (127, 127), TFT.RED)
# Horizontal line: tft.hline((x_start, y_start), length, color)
tft.hline((10, 64), 108, TFT.YELLOW)
# Hollow circle outline: tft.circle((x_center, y_center), radius, color)
tft.circle((64, 64), 30, TFT.CYAN)

# Solid filled circle: tft.fillcircle((x_center, y_center), radius, color)
tft.fillcircle((64, 64), 15, TFT.RED)
#to erase screen
#tft.fill(TFT.BLACK)