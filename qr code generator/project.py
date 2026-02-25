# import qrcode

# #Taking upi id as a input
# upi_id = input("Enter your UPI ID: ")

# #upi://pay?pa=UPI_ID&pn=NAME&am=AMOUNT&cu=CURRENCY&tn=MESSAGE

# #Defining the payment URL based on the UPI ID and the payment app
# #You can modify these URLs based  on the payment apps you want to support

# phonepe_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"
# # patym_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"
# # googlepay_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"

# #create QR codes for each payment app
# phonepe_qr = qrcode.make(phonepe_url)
# # patym_qr = qrcode.make(patym_url)
# # googlepay_qr = qrcode.make(googlepay_url)

# #save the QR codes as image files
# phonepe_qr.save("phonepe_qr.png")
# # patym_qr.save("patym_qr.png")
# # googlepay_qr.save("googlepay_qr.png")

# #display the QR codes( you may need to install Pil/Pillow library for this)
# phonepe_qr.show()
# # patym_qr.show()
# # googlepay_qr.show()

import qrcode

# Take inputs
upi_id = input("Enter your UPI ID (example@bank): ")
name = input("Enter recipient name: ")
amount = input("Enter amount (leave blank for any amount): ")

# Validate UPI ID
if "@" not in upi_id:
    print("❌ Invalid UPI ID format")
    exit()

# Build UPI URL
upi_url = f"upi://pay?pa={upi_id}&pn={name}&cu=INR"

if amount:
    upi_url += f"&am={amount}"

upi_url += "&tn=UPI Payment"

# Generate QR
qr = qrcode.make(upi_url)

# Save QR
file_name = "payment_qr.png"
qr.save(file_name)

print(f"✅ QR Code generated successfully: {file_name}")

# Optional: display
qr.show()


## add data base to this project