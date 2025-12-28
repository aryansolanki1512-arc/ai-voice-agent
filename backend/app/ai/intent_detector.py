import re

# ----------------------------
# Helpers
# ----------------------------
def clean_date_text(text: str) -> str:
    text = text.lower()

    replacements = {
        "twenty twenty": "twenty",
        "on on": "on",
        "the the": "the",
        "of of": "of",
        "at at": "at",
    }

    for k, v in replacements.items():
        text = text.replace(k, v)

    return text.strip()


def clean_time_text(text: str) -> str:
    text = text.lower()

    replacements = {
        "o clock": "o'clock",
        "oclock": "o'clock",
        "six p m": "six pm",
        "p . m .": "pm",
        "a . m .": "am",
        "at ": "",
        "at": "",
    }

    for k, v in replacements.items():
        text = text.replace(k, v)

    return text.strip()


def detect_name(text: str):
    text = text.strip()
    if len(text.split()) <= 3 and text.replace(" ", "").isalpha():
        return text.title()
    return None


# ----------------------------
# Intent detection
# ----------------------------
def detect_intent(text: str) -> dict:
    text = text.lower().strip()

    # ============================
    # NAME DETECTION (UNCHANGED)
    # ============================
    name_match = re.search(
        r"(my name is|i am|this is)\s+([a-zA-Z ]{2,})",
        text
    )
    if name_match:
        return {
            "intent": "PROVIDE_NAME",
            "name_text": name_match.group(2).strip().title()
        }

    if re.fullmatch(r"[a-zA-Z]{2,}(?:\s[a-zA-Z]{2,})?", text):
        return {
            "intent": "PROVIDE_NAME",
            "name_text": text.title()
        }

    # ============================
    # Primary intents (UNCHANGED)
    # ============================
    if any(word in text for word in ["book", "appointment", "schedule"]):
        return {"intent": "BOOK_APPOINTMENT"}

    if any(word in text for word in ["cancel", "delete"]):
        return {"intent": "CANCEL_APPOINTMENT"}

    if any(word in text for word in ["reschedule", "change"]):
        return {"intent": "RESCHEDULE_APPOINTMENT"}

    if any(word in text for word in ["hello", "hi", "hey"]):
        return {"intent": "GREETING"}

    if any(word in text for word in ["thanks", "thank you", "okay", "ok", "no thank"]):
        return {"intent": "CONFIRMATION"}

    # ============================
    # 🔥 IMPROVED DATE DETECTION
    # ============================
    if (
        re.search(
            r"(january|february|march|april|may|june|july|august|"
            r"september|october|november|december)",
            text
        )
        or re.search(r"\b(today|tomorrow|tonight)\b", text)
        or re.search(
            r"\b("
            r"first|second|third|fourth|fifth|sixth|seventh|"
            r"eighth|ninth|tenth|eleventh|twelfth|thirteenth|"
            r"fourteenth|fifteenth|sixteenth|seventeenth|"
            r"eighteenth|nineteenth|twentieth|"
            r"twenty first|twenty second|twenty third|"
            r"twenty fourth|twenty fifth|twenty sixth|"
            r"twenty seventh|twenty eighth|twenty ninth|"
            r"thirtieth|thirty first"
            r")\b",
            text
        )
    ):
        return {
            "intent": "PROVIDE_DATE",
            "date_text": clean_date_text(text)
        }

    # ============================
    # Time detection (UNCHANGED)
    # ============================
    if re.search(r"\b(am|pm|a\.m\.|p\.m\.|o'clock|oclock)\b", text):
        return {
            "intent": "PROVIDE_TIME",
            "time_text": clean_time_text(text)
        }

    if re.search(r"\b\d{1,2}(:\d{2})?\b", text):
        return {
            "intent": "PROVIDE_TIME",
            "time_text": clean_time_text(text)
        }

    if re.search(
        r"\b(one|two|three|four|five|six|seven|eight|nine|ten|"
        r"eleven|twelve|thirteen|fourteen|fifteen|sixteen|"
        r"seventeen|eighteen|nineteen|twenty)\b",
        text
    ):
        return {
            "intent": "PROVIDE_TIME",
            "time_text": clean_time_text(text)
        }

    return {"intent": "UNKNOWN"}
