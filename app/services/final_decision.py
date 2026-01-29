def final_decision(validation, signature=None, qr=None):
    if not validation["valid"]:
        return False

    if signature and signature.get("signed"):
        return signature.get("valid", False)

    if qr and qr.get("qr_found"):
        return qr.get("valid", False)

    return validation["valid"]
