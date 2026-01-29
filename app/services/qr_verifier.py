import cv2
from pyzbar.pyzbar import decode
import requests


def verify_qr(image_path: str):
    try:
        image = cv2.imread(image_path)
        decoded = decode(image)

        if not decoded:
            return {
                "checked": True,
                "qr_found": False,
                "valid": False
            }

        qr_data = decoded[0].data.decode("utf-8")

        if qr_data.startswith("http"):
            try:
                r = requests.get(qr_data, timeout=5)
                return {
                    "checked": True,
                    "qr_found": True,
                    "type": "URL",
                    "target": qr_data,
                    "valid": r.status_code == 200
                }
            except Exception:
                return {
                    "checked": True,
                    "qr_found": True,
                    "type": "URL",
                    "target": qr_data,
                    "valid": False
                }

        return {
            "checked": True,
            "qr_found": True,
            "type": "TEXT",
            "value": qr_data,
            "valid": True
        }

    except Exception as e:
        return {
            "checked": False,
            "error": str(e)
        }
