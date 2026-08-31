import sys


def main() -> None:
    if (len(sys.argv) != 2):
        print(
            "[ERROR] Please provide only one"
            " argument: the configuration JSON file."
        )
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("Pacman game interrupted by user.")


        