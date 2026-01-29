import datetime

def validate_nik(nik: str):
    if not nik.isdigit() or len(nik) != 16:
        return False, "Format NIK tidak valid"

    day = int(nik[6:8])
    month = int(nik[8:10])
    year = int(nik[10:12])

    if day > 40:
        day -= 40

    try:
        datetime.date(1900 + year, month, day)
    except ValueError:
        return False, "Tanggal lahir pada NIK tidak valid"

    return True, "NIK valid"
