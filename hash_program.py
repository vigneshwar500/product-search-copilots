import hashlib
import hmac
message = "Message sent over insecure network"
key = b"secretkey"
hash_value = hashlib.sha256(message.encode()).hexdigest()
mac_value = hashlib.sha256(key + message.encode()).hexdigest()
hmac_value = hmac.new(key, message.encode(), hashlib.sha256).hexdigest()
print("Original Message:", message)

print("\nHASH Value:")
print(hash_value)

print("\nMAC Value:")
print(mac_value)

print("\nHMAC Value:")
print(hmac_value)