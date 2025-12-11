import uvicorn

from pysim.uwsgi import app


def main():
    uvicorn.run(app, uds="/tmp/pysim/.Pysim", log_level="error")


main()
