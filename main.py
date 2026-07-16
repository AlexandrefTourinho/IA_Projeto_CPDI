"""
===============================================================================
ARQUIVO: main.py

Ponto de entrada do sistema.

===============================================================================
"""

from app.views.splash import SplashScreen
from app.version import APP_NAME, VERSION


def main():

    print("=" * 50)
    print(APP_NAME)
    print("Versão:", VERSION)
    print("=" * 50)

    app = SplashScreen()
    app.mainloop()


if __name__ == "__main__":
    main()