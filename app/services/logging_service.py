import logging
import uuid
from datetime import datetime

logger = logging.getLogger("graphrag")
logger.setLevel(logging.DEBUG)

ch = logging.StreamHandler()
ch.setLevel(logging.DEBUG)
formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")
ch.setFormatter(formatter)
logger.addHandler(ch)

class LogService:
    def log(self, request_id: str, step: str, input_data, output_data):
        entry = {
            "request_id": request_id,
            "timestamp": datetime.utcnow().isoformat(),
            "step": step,
            "input": str(input_data),
            "output": str(output_data),
        }
        logger.info(f"{step} | input={input_data} | output={output_data}")
        return entry

log_service = LogService()
