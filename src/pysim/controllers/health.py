from pysim.app import app


@app.get("/probe/healthy")
def probe_healthy():
    return {}
