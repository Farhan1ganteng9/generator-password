"""Pembuat password acak yang aman memakai modul secrets."""

import secrets
import string

KELOMPOK = [string.ascii_lowercase, string.ascii_uppercase,
            string.digits, "!@#$%^&*()-_=+"]


def buat_password(panjang=16):
    if panjang < 8:
        raise ValueError("Panjang password minimal 8 karakter.")
    # Pastikan ada minimal satu karakter dari tiap kelompok.
    karakter = [secrets.choice(kelompok) for kelompok in KELOMPOK]
    semua = "".join(KELOMPOK)
    karakter += [secrets.choice(semua) for _ in range(panjang - len(karakter))]
    secrets.SystemRandom().shuffle(karakter)
    return "".join(karakter)


def main():
    print("=== Generator Password ===")
    isian = input("Panjang password (kosongkan untuk 16): ").strip()
    try:
        panjang = int(isian) if isian else 16
        print(f"Password kamu: {buat_password(panjang)}")
    except ValueError as galat:
        print(f"Kesalahan: {galat}")


if __name__ == "__main__":
    main()
