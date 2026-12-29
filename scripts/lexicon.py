def load_nrc_lexicon(path):
    """Read word, emotion and binary association flag from an NRC TSV."""
    lexicon = {}
    with open(path, "r", encoding="utf-8-sig") as source:
        for number, line in enumerate(source, start=1):
            if not line.strip():
                continue
            fields = [field.strip() for field in line.split("\t")]
            if len(fields) != 3 or not all(fields[:2]) or fields[2] not in {"0", "1"}:
                raise ValueError(
                    f"Invalid NRC entry on line {number}: expected word, emotion "
                    "and 0 or 1 separated by tabs"
                )
            word, emotion, flag = fields
            if flag == "1":
                lexicon.setdefault(emotion, set()).add(word)
    return lexicon
