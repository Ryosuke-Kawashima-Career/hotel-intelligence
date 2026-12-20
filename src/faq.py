def generate(hotel):
    time = hotel[7]
    return {"question": "When can I check in?",
            "answer": f"From {time}." if time else "Unknown",
            "evidence": "check_in" if time else None}
