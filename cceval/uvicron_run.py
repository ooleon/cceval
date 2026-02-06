import string

import uvicorn


def main():
    """
    The main entry point of the program.

    """
    uvicorn.run("cceval.pokewapper:app",
                host='0.0.0.0', port=8002, log_level="info", reload=True, workers=1)


if __name__ == '__main__':
    main()
