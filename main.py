import random

def play_game():
    print("=== GAME TEBAK ANGKA ===")
    print("Saya memilih angka antara 1 sampai 100.")
    print("Kamu punya 7 kesempatan untuk menebak.\n")

    secret_number = random.randint(1, 100)
    attempts = 7

    while attempts > 0:
        try:
            guess = int(input(f"Sisa kesempatan {attempts}. Masukkan tebakanmu: "))

            if guess < 1 or guess > 100:
                print("Masukkan angka antara 1 sampai 100!\n")
                continue

            if guess < secret_number:
                print("Terlalu kecil!\n")
            elif guess > secret_number:
                print("Terlalu besar!\n")
            else:
                print("🎉 Selamat! Kamu berhasil menebak angka!")
                return

            attempts -= 1

        except ValueError:
            print("Masukkan angka yang valid!\n")

    print(f"😢 Kesempatan habis! Angkanya adalah {secret_number}.")

def main():
    while True:
        play_game()
        again = input("\nMain lagi? (y/n): ").lower()
        if again != 'y':
            print("Terima kasih sudah bermain!")
            break

if __name__ == "__main__":
    main()
