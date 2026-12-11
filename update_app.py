import subprocess
import sys

import main

UPDATE_TIMEOUT = 900


def run_update():
    if main.VW_BACKEND != "android-app":
        main.logger.info("VW app update skipped: backend is %s", main.VW_BACKEND)
        return 0
    try:
        result = main._run_android("update", timeout=UPDATE_TIMEOUT)
    except subprocess.TimeoutExpired:
        main.logger.error("VW app update failed: vw_timeout")
        return 1
    output = (result.stdout or result.stderr).strip()
    if result.returncode != 0:
        main.logger.error("VW app update failed: %s", output)
        return 1
    main.logger.info("VW app update: %s", output)
    return 0


if __name__ == "__main__":
    sys.exit(run_update())
