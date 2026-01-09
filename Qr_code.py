import qrcode
import os
import shutil

website_link = 'https://www.youtube.com/watch?v=09Ry6MCpFb4&list=RD09Ry6MCpFb4&start_radio=1'

# Create QR code
qr = qrcode.QRCode(version=1, box_size=5, border=5)
qr.add_data(website_link)
qr.make()
img = qr.make_image(fill_color='black', back_color='white')

user_folder = os.path.expanduser("~")
temp_path = os.path.join(user_folder, "youtube_qr_temp.png")
img.save(temp_path)

# Step 2: Move safely to Desktop
desktop_folder = os.path.join(user_folder, "Desktop")
os.makedirs(desktop_folder, exist_ok=True)  # Ensure Desktop exists
final_path = os.path.join(desktop_folder, "youtube_qr.png")

# Use shutil.move to handle permissions safely
shutil.move(temp_path, final_path)

print(f"QR code successfully saved to Desktop at:\n{final_path}")

# Optional: open the file automatically
try:
    os.startfile(final_path)  # Opens the image with default viewer
except Exception as e:
    print("Cannot open file automatically:", e)
