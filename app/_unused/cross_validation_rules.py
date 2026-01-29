CROSS_RULES = {
    "NAMA": {
        "mandatory": True,
        "fuzzy": True,
        "min_similarity": 0.9
    },
    "INSTITUSI": {
        "mandatory": True,
        "fuzzy": True,
        "min_similarity": 0.85
    },
    "PROGRAM_STUDI": {
        "mandatory": False,
        "fuzzy": True,
        "min_similarity": 0.8
    },
    "GELAR": {
        "mandatory": False,
        "exact": True
    },
    "PROVINSI": {
        "mandatory": False,
        "fuzzy": True,
        "min_similarity": 0.8
    }
}
