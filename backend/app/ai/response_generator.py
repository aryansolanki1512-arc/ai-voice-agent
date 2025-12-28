def generate_response(intent_data: dict) -> str:
    intent = intent_data.get("intent")

    # ----------------------------
    # Booking flow
    # ----------------------------
    if intent == "BOOK_APPOINTMENT":
        return (
            "Sure, I can help you book an appointment. "
            "May I have your name, please?"
        )

    # ----------------------------
    # Name provided
    # ----------------------------
    if intent == "PROVIDE_NAME":
        name = intent_data.get("name_text", "").strip()
        if name:
            return (
                f"Thanks {name}. "
                "Please tell me the date you prefer."
            )
        return "May I have your name, please?"

    # ----------------------------
    # Date provided
    # ----------------------------
    if intent == "PROVIDE_DATE":
        date_text = intent_data.get("date_text", "").strip()
        return (
            f"Okay, you want an appointment on {date_text}. "
            "What time works best for you?"
        )

    # ----------------------------
    # Time provided
    # ----------------------------
    if intent == "PROVIDE_TIME":
        time_text = intent_data.get("time_text", "").strip()
        return (
            f"Great, {time_text} works. "
            "Your appointment has been successfully scheduled. "
            "Is there anything else I can help you with?"
        )

    # ----------------------------
    # Cancel / Reschedule
    # ----------------------------
    if intent == "CANCEL_APPOINTMENT":
        return (
            "I can help you cancel your appointment. "
            "Please tell me the date of the appointment."
        )

    if intent == "RESCHEDULE_APPOINTMENT":
        return (
            "I can help you reschedule your appointment. "
            "Please tell me the new date you prefer."
        )

    # ----------------------------
    # Greeting
    # ----------------------------
    if intent == "GREETING":
        return "Hello! How can I assist you today?"

    # ----------------------------
    # Confirmation / Goodbye
    # ----------------------------
    if intent == "CONFIRMATION":
        return "You're welcome! Have a great day."

    # ----------------------------
    # Fallback
    # ----------------------------
    return (
        "Sorry, I didn’t quite catch that. "
        "Could you please repeat it?"
    )
