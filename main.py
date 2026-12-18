from menu_utama import tampilkan_menu_utama


def main():
    try:
        tampilkan_menu_utama()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan.")


if __name__ == "__main__":
    main()