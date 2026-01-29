import re
from typing import Dict


class EntityExtractor:
    def __init__(self):
        self.patterns = {
            # === UMUM ===
            "NAMA": re.compile(r"NAMA\s*[:\-]?\s*([A-Z\s]+)", re.IGNORECASE),
            "NIP": re.compile(r"\b\d{18}\b"),
            # "NIK": re.compile(r"\b\d{16}\b"),

            # === IJAZAH ===
            # "FAKULTAS": re.compile(r"FAKULTAS\s*[:\-]?\s*(.+)", re.IGNORECASE),
            # "JURUSAN": re.compile(r"JURUSAN\s*[:\-]?\s*(.+)", re.IGNORECASE),
            "PROGRAM_STUDI": re.compile(
                r"(PROGRAM STUDI|PRODI)\s*[:\-]?\s*(.+)",
                re.IGNORECASE
            ),
            # "GELAR": re.compile(r"(GELAR|DENGAN GELAR)\s*[:\-]?\s*(.+)", re.IGNORECASE),
            # "TANGGAL_LULUS": re.compile(
            #     r"\b(\d{1,2}\s+[A-Z]+\s+\d{4})\b",
            #     re.IGNORECASE
            # ),
            # "TAHUN_LULUS": re.compile(r"\b(?:19|20)\d{2}\b"),

            # === SERTIFIKAT ===
            # "INSTITUSI": re.compile(
            #     r"(OLEH|DIBERIKAN OLEH|INSTITUSI)\s*[:\-]?\s*(.+)",
            #     re.IGNORECASE
            # ),

            # === SK ===
            "JABATAN": re.compile(r"JABATAN\s*[:\-]?\s*(.+)", re.IGNORECASE),
            "UNIT_KERJA": re.compile(
                r"(UNIT KERJA|SATKER)\s*[:\-]?\s*(.+)",
                re.IGNORECASE
            ),
            # "KEBUTUHAN_JABATAN": re.compile(
            #     r"KEBUTUHAN JABATAN\s*[:\-]?\s*(.+)",
            #     re.IGNORECASE
            # ),

            # === KTP ===
            # "NIK": re.compile(r"\b\d{16}\b"),
            # "NIK": re.compile(r"(?:NIK\s*[:\-]?\s*)?(\d{16})",re.IGNORECASE),
            "TANGGAL_LAHIR": re.compile(
                r"(LAHIR|TTL|TEMPAT/TGL LAHIR)\s*[:\-]?\s*(.+)",
                re.IGNORECASE
            ),
            "JENIS_KELAMIN": re.compile(
                r"(JENIS KELAMIN|J.K)\s*[:\-]?\s*(.+)",
                re.IGNORECASE
            ),
            "NIK": re.compile(
                r"NIK\s*[:\-]?\s*(\d{16})",
                re.IGNORECASE
            ),
            "AGAMA": re.compile(
                r"AGAMA\s*[:\-]?\s*(.+)",
                re.IGNORECASE
            ),
            "PEKERJAAN": re.compile(
                r"PEKERJAAN\s*[:\-]?\s*(.+)",
                re.IGNORECASE
            )
        }

    def extract(self, text: str) -> Dict[str, Dict]:
        results = {}
        text = self._normalize(text)
        lines = text.split("\n")

        # if entity == "NIK":
        # print("DEBUG OCR TEXT:", text)

        for entity, pattern in self.patterns.items():
            for line in lines:
                match = pattern.search(line)
                if match:
                    # If there are capturing groups, use the last one. Otherwise use the whole match.
                    group_idx = match.lastindex if match.lastindex is not None else 0
                    value = match.group(group_idx).strip()
                    results[entity] = {
                        "value": value,
                        "confidence": self._confidence(entity),
                        "source": line.strip()
                    }
                    break

        return results

    def _normalize(self, text: str) -> str:
        text = text.upper()
        text = re.sub(r"[^\w\s\/\-\.:]", "", text)
        return text

    def _normalize_digits(self, text: str) -> str:
        replacements = {
            "O": "0",
            "I": "1",
            "L": "1",
            "B": "8",
            "S": "5"
        }
        for k, v in replacements.items():
            text = text.replace(k, v)

        # hapus spasi & dash antar angka
        text = re.sub(r"(?<=\d)[\s\-]+(?=\d)", "", text)
        return text

    def _confidence(self, entity: str) -> float:
        confidence_map = {
            "NIK": 0.95,
            "NIP": 0.95,
            # "NAMA": 0.85,
            # "FAKULTAS": 0.85,
            # "JURUSAN": 0.85,
            # "PROGRAM_STUDI": 0.85,
            # "GELAR": 0.8,
            # "TANGGAL_LULUS": 0.85,
            # "TAHUN_LULUS": 0.85,
            # "INSTITUSI": 0.8,
            "JABATAN": 0.8,
            "UNIT_KERJA": 0.8,
            # "KEBUTUHAN_JABATAN": 0.8,
            "TANGGAL_LAHIR": 0.9,
            "JENIS_KELAMIN": 0.9,
            "AGAMA": 0.9,
            "PEKERJAAN": 0.9,
            "PROVINSI": 0.9
        }
        return confidence_map.get(entity, 0.7)
