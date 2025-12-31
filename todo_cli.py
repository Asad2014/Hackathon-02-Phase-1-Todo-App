"""
Main application entry point for the Todo CLI application.
"""
from app import Application


def main():
    """
    Main function that instantiates Application and calls run().
    """
    app = Application()
    app.run()


if __name__ == "__main__":
    main()