import pyotp
secret = "P4BULK25BMAORNU2QUWSDPAY7YNQ6E"
print("Your PC OTP:", pyotp.TOTP(secret).now())
