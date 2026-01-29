from pyhanko.pdf_utils.reader import PdfFileReader
from pyhanko.sign.validation import async_validate_pdf_signature
from pyhanko_certvalidator import ValidationContext
from cryptography import x509
from cryptography.hazmat.backends import default_backend
import os


BSSN_TRUSTED_KEYWORDS = [
    "BADAN SIBER DAN SANDI NEGARA",
    "LEMBAGA SANDI NEGARA",
    "BSRE",
    "OSD",
    "KEMENTERIAN AGAMA",
    "BADAN KEPEGAWAIAN NEGARA",
    "KEMENTERIAN PANRB"
]


def load_cert(path: str):
    with open(path, "rb") as f:
        return x509.load_pem_x509_certificate(f.read(), default_backend())


async def verify_pdf_signature(pdf_path: str) -> dict:
    try:
        cert_dir = "app/certs"
        trust_roots = []

        for fname in os.listdir(cert_dir):
            if fname.endswith(".pem"):
                trust_roots.append(load_cert(os.path.join(cert_dir, fname)))

        vc = ValidationContext(
            trust_roots=trust_roots,
            allow_fetching=True,
            revocation_mode="soft-fail"
        )

        with open(pdf_path, "rb") as f:
            reader = PdfFileReader(f)

            if not reader.embedded_signatures:
                return {
                    "checked": True,
                    "signed": False,
                    "psre_valid": False,
                    "reason": "Tidak ada tanda tangan digital"
                }

            sig = reader.embedded_signatures[0]
            status = await async_validate_pdf_signature(sig, vc)

            signing_cert = status.signing_cert
            issuer = signing_cert.issuer.rfc4514_string().upper()
            subject = signing_cert.subject.rfc4514_string()

            psre_valid = any(k in issuer for k in BSSN_TRUSTED_KEYWORDS)

            return {
                "checked": True,
                "signed": True,
                "valid": status.valid,
                "trusted": status.trusted,
                "intact": status.intact,
                "psre_valid": psre_valid,
                "issuer": issuer,
                "signer": subject,
                "timestamp": str(status.timestamp) if status.timestamp else None
            }

    except Exception as e:
        return {
            "checked": False,
            "error": str(e)
        }
