import spidev
import RPi.GPIO as GPIO
from PIL import Image
import time
import sys

# Config
SPI_BUS = 0
SPI_DEVICE = 0
SPI_SPEED = 24000000  # Increased from 16MHz to 24MHz
PIN_DC = 25
PIN_RESET = 24
LCD_WIDTH = 240
LCD_HEIGHT = 320

class Display:
    def __init__(self, spi, dc_pin, reset_pin):
        self.spi = spi
        self.dc_pin = dc_pin
        self.reset_pin = reset_pin
        self.x0_last = -1
        self.x1_last = -1
        self.y0_last = -1
        self.y1_last = -1
        GPIO.setup(dc_pin, GPIO.OUT)
        GPIO.setup(reset_pin, GPIO.OUT)
        self.init()

    def cmd(self, c):
        GPIO.output(self.dc_pin, GPIO.LOW)
        self.spi.xfer2([c])

    def data(self, d):
        GPIO.output(self.dc_pin, GPIO.HIGH)
        for i in range(0, len(d), 4096):
            self.spi.xfer2(d[i:i+4096])

    def init(self):
        # Hardware reset
        GPIO.output(self.reset_pin, GPIO.HIGH)
        time.sleep(0.005)
        GPIO.output(self.reset_pin, GPIO.LOW)
        time.sleep(0.020)
        GPIO.output(self.reset_pin, GPIO.HIGH)
        time.sleep(0.150)
        
        # Software reset & init sequence
        self.cmd(0x01); time.sleep(0.150)  # SWRESET
        self.cmd(0x11); time.sleep(0.150)  # SLPOUT
        
        # Power control
        self.cmd(0xC0); self.data([0x23])  # PWCTR1 - VRH[5:0]
        self.cmd(0xC1); self.data([0x10])  # PWCTR2 - SAP[2:0];BT[3:0]
        self.cmd(0xC5); self.data([0x3E, 0x28])  # VMCTR1 - Contrast
        self.cmd(0xC7); self.data([0x86])  # VMCTR2
        
        # Memory access & pixel format
        self.cmd(0x36); self.data([0x48])  # MADCTL - MX, MY, MV, BGR
        self.cmd(0x3A); self.data([0x55])  # PIXFMT - 16-bit
        
        # Frame rate
        self.cmd(0xB1); self.data([0x00, 0x18])  # FRMCTR1
        
        # Display function
        self.cmd(0xB6); self.data([0x08, 0x82, 0x27])  # DFUNCTR
        
        # Gamma
        self.cmd(0xE0); self.data([0x0F, 0x31, 0x2B, 0x0C, 0x0E, 0x08,
                                   0x4E, 0xF1, 0x37, 0x07, 0x10, 0x03,
                                   0x0E, 0x09, 0x00])  # GMCTRP1
        self.cmd(0xE1); self.data([0x00, 0x0E, 0x14, 0x03, 0x11, 0x07,
                                   0x31, 0xC1, 0x48, 0x08, 0x0F, 0x0C,
                                   0x31, 0x36, 0x0F])  # GMCTRN1
        
        self.cmd(0x29)  # DISPON
        time.sleep(0.100)

    def set_addr(self, x0, y0, x1, y1):
        # Cache address window to avoid redundant commands
        if x0 != self.x0_last or x1 != self.x1_last:
            self.cmd(0x2A)  # CASET
            self.data([x0 >> 8, x0 & 0xFF, x1 >> 8, x1 & 0xFF])
            self.x0_last, self.x1_last = x0, x1
        if y0 != self.y0_last or y1 != self.y1_last:
            self.cmd(0x2B)  # PASET
            self.data([y0 >> 8, y0 & 0xFF, y1 >> 8, y1 & 0xFF])
            self.y0_last, self.y1_last = y0, y1

    def show(self, img):
        # Handle GIF transparency and background properly
        if img.mode == 'P':
            # GIF with palette - check for transparency
            if 'transparency' in img.info:
                # Create a background with the GIF's background color or black
                bg_color = (0, 0, 0)
                if 'background' in img.info:
                    bg_idx = img.info['background']
                    palette = img.getpalette()
                    if palette:
                        bg_color = tuple(palette[bg_idx*3:bg_idx*3+3])
                
                rgba = img.convert('RGBA')
                background = Image.new('RGB', rgba.size, bg_color)
                background.paste(rgba, mask=rgba.split()[3])
                img = background
            else:
                img = img.convert('RGB')
        elif img.mode == 'RGBA':
            # Handle RGBA images
            background = Image.new('RGB', img.size, (0, 0, 0))
            background.paste(img, mask=img.split()[3])
            img = background
        else:
            img = img.convert('RGB')
        
        # Resize first, then rotate
        img = img.resize((LCD_HEIGHT, LCD_WIDTH), Image.LANCZOS).rotate(-90, expand=True)
        pixels = []
        for r, g, b in img.getdata():
            rgb565 = ((r & 0xF8) << 8) | ((g & 0xFC) << 3) | (b >> 3)
            pixels.extend([(rgb565 >> 8) & 0xFF, rgb565 & 0xFF])
        
        self.set_addr(0, 0, LCD_WIDTH - 1, LCD_HEIGHT - 1)
        self.cmd(0x2C)  # RAMWR
        self.data(pixels)

    def show_gif(self, path):
        img = Image.open(path)
        if not getattr(img, "is_animated", False):
            self.show(img)
            return
        
        try:
            while True:
                for frame in range(img.n_frames):
                    img.seek(frame)
                    self.show(img.copy())
                    time.sleep(img.info.get('duration', 100) / 1000.0)
        except KeyboardInterrupt:
            pass

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 screen.py image.png")
        sys.exit(1)

    GPIO.setmode(GPIO.BCM)
    spi = spidev.SpiDev()
    spi.open(SPI_BUS, SPI_DEVICE)
    spi.max_speed_hz = SPI_SPEED

    try:
        display = Display(spi, PIN_DC, PIN_RESET)
        display.show_gif(sys.argv[1])
    finally:
        spi.close()
        GPIO.cleanup()