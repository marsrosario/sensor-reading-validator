import json
import math
from pathlib import Path

def validate(readings):
    results = []
    for i, reading in enumerate(readings, 1):
        sensor = reading.get("sensor")
        raw = reading.get("value")
        numeric = None
        reason = ""
        if not isinstance(sensor, str) or not sensor.strip():
            reason = "Missing sensor"
        else:
            try:
                numeric = float(raw)
                if not math.isfinite(numeric):
                    reason = "Non-finite value"
                elif not -50 <= numeric <= 100:
                    reason = "Out of range"
            except (TypeError, ValueError):
                reason = "Invalid number"
        results.append({"id": i, "sensor": sensor, "value": raw, "numeric": None if reason else numeric, "reason": reason, "status": "rejected" if reason else "valid"})
    return results


def build(data, output=None):
    template = Path(__file__).with_name("template.html").read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False, allow_nan=False).replace("<", "\\u003c")
    target = Path(output) if output else Path(__file__).with_name("index.html")
    target.write_text(template.replace("__DATA__", payload), encoding="utf-8")
    return target

if __name__ == "__main__":
    sample = json.loads(Path(__file__).with_name("sample_data.json").read_text())
    print(build(validate(sample)))
