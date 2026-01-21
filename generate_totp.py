import time
import hmac
import hashlib
import struct

def generate_totp(secret_key):
    """
    Generates a 10-digit TOTP using HMAC-SHA-512.

    :param secret_key: The shared secret as a string.
    :return: A 10-digit TOTP as a string.
    """
    # Convert the secret key to bytes
    key = secret_key.encode('utf-8')
    
    # Get the current time step (T)
    # T = floor((Current Unix time - T0) / X)
    # With T0=0 and X=30, this simplifies to:
    time_step = int(time.time() // 30)
    
    # Pack the time step into an 8-byte big-endian binary string
    time_bytes = struct.pack('>Q', time_step)
    
    # Calculate the HMAC-SHA-512 hash
    hash_digest = hmac.new(key, time_bytes, hashlib.sha512).digest()
    
    # Dynamic Truncation (as per RFC 4226)
    # 1. Get the last 4 bits of the hash as the offset
    offset = hash_digest[-1] & 0x0F
    
    # 2. Get 4 bytes from the hash starting at the offset
    truncated_hash = hash_digest[offset : offset + 4]
    
    # 3. Unpack the 4 bytes as a 31-bit integer
    # The `& 0x7FFFFFFF` ensures we have a positive 31-bit number
    code = struct.unpack('>I', truncated_hash)[0] & 0x7FFFFFFF
    
    # 4. Use modulo to get a 10-digit number
    # The standard is 10**6 for 6 digits, we need 10**10 for 10 digits.
    otp_value = code % (10**10)
    
    # 5. Format the OTP to be exactly 10 digits, padding with leading zeros if necessary
    return "{:010d}".format(otp_value)

if __name__ == "__main__":
    # --- IMPORTANT: REPLACE WITH YOUR EMAIL ---
    YOUR_EMAIL = "shindeshreeharsh157@gmail.com"
    
    shared_secret = YOUR_EMAIL + "HENNGECHALLENGE004"
    
    totp = generate_totp(shared_secret)
    
    print(f"Your email (userid): {YOUR_EMAIL}")
    print(f"Generated TOTP (password): {totp}")
    print("\nThis password is valid for the next 30 seconds.")