import os
import json
import uuid
import psutil
from hashlib import pbkdf2_hmac
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

# --- Konfigurasi USB & Enkripsi ---
KEY_FILE_NAME = ".my_crypto_app_key"
LOCAL_CONFIG_FILE = "auth.config"
HARDCODED_SECRET = "ini-adalah-kunci-rahasia-saya-yang-sangat-panjang-12345"

# Konfigurasi PBKDF2 (key derivation)
SALT_SIZE = 16
KEY_SIZE = 32  # 256-bit key
ITERATIONS = 100000
HASH_ALG = "sha256"


# --- Fungsi Enkripsi Config ---
def encrypt_config(plain_text_key, password):
    """Mengenkripsi teks (kunci USB) menggunakan AES-GCM."""
    salt = get_random_bytes(SALT_SIZE)
    key = pbkdf2_hmac(HASH_ALG, password.encode("utf-8"), salt, ITERATIONS, KEY_SIZE)

    cipher = AES.new(key, AES.MODE_GCM)
    ciphertext, tag = cipher.encrypt_and_digest(plain_text_key.encode("utf-8"))

    encrypted_data = {
        "salt": salt.hex(),
        "nonce": cipher.nonce.hex(),
        "tag": tag.hex(),
        "ciphertext": ciphertext.hex(),
    }
    return json.dumps(encrypted_data).encode("utf-8")


def decrypt_config(encrypted_data_bytes, password):
    """Mendekripsi file config terenkripsi dan memverifikasi integritasnya."""
    try:
        encrypted_data = json.loads(encrypted_data_bytes.decode("utf-8"))
        salt = bytes.fromhex(encrypted_data["salt"])
        nonce = bytes.fromhex(encrypted_data["nonce"])
        tag = bytes.fromhex(encrypted_data["tag"])
        ciphertext = bytes.fromhex(encrypted_data["ciphertext"])

        key = pbkdf2_hmac(HASH_ALG, password.encode("utf-8"), salt, ITERATIONS, KEY_SIZE)

        cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
        plain_text_bytes = cipher.decrypt_and_verify(ciphertext, tag)
        return plain_text_bytes.decode("utf-8")

    except Exception as e:
        print(f"❌ Dekripsi gagal: {e}")
        return None


# --- Utilitas USB ---
def find_removable_drives():
    """Mendeteksi semua removable drive (USB)."""
    drives = []
    for partition in psutil.disk_partitions():
        if "removable" in partition.opts or not "fixed" in partition.opts:
            drives.append(partition.mountpoint)
    return drives


def main():
    usb_drives = find_removable_drives()
    if not usb_drives:
        print("❌ Tidak ada USB drive terdeteksi.")
        return

    print("\n📂 Removable drives yang terdeteksi:")
    for i, drive in enumerate(usb_drives):
        print(f"  [{i}] {drive}")

    try:
        choice = int(input("\nPilih drive yang ingin digunakan sebagai USB key: "))
        target_drive_path = usb_drives[choice]
    except (ValueError, IndexError):
        print("Pilihan tidak valid. Keluar.")
        return

    print(f"\n🔑 Menyiapkan USB key di: {target_drive_path}")

    # Generate key unik untuk USB
    secret_key = str(uuid.uuid4())
    key_file_path = os.path.join(target_drive_path, KEY_FILE_NAME)

    try:
        # Simpan key ke USB
        with open(key_file_path, "w") as f:
            f.write(secret_key)

        # Enkripsi key ke file lokal
        print("🔒 Mengenkripsi key ke file konfigurasi lokal...")
        encrypted_config_data = encrypt_config(secret_key, HARDCODED_SECRET)

        with open(LOCAL_CONFIG_FILE, "wb") as f:
            f.write(encrypted_config_data)

        print("\n✅ Sukses!")
        print(f"🔹 File USB key: {key_file_path}")
        print(f"🔹 File konfigurasi terenkripsi: {LOCAL_CONFIG_FILE}")

    except Exception as e:
        print(f"\n❌ Terjadi kesalahan: {e}")
        print("Periksa izin akses dan coba lagi.")


if __name__ == "__main__":
    main()
