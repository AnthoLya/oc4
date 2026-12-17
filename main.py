from controllers.application import Application
from utils.constantes import PROGRAM_INTERRUPTED


def main():
    try:
        Application().run()
    except (KeyboardInterrupt, EOFError):
        print(PROGRAM_INTERRUPTED)


if __name__ == "__main__":
    main()
