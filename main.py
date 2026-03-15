'''
We are going to use python library like qrcode and convert url to qr
'''

import qrcode

url = input("Enter your URL: ")
filename = input("Enter filename to save: ")

if not filename.endswith(".png"):
    filename += ".png"

img = qrcode.make(url)
img.save(filename)

print("QR Code generated and saved as", filename)