 def evaluate_answers(questions, answers):

    score = 0
    feedback = []
    correctness = []

    for ans in answers:

        if not ans or ans.strip() == "":
            feedback.append("No answer provided")
            correctness.append("wrong")

        elif any(x in ans.lower() for x in ["don't know", "dont know", "no idea"]):
            feedback.append("Lacks knowledge")
            correctness.append("wrong")

        elif len(ans.split()) < 6:
            feedback.append("Too short")
            correctness.append("partial")

        elif len(ans.split()) < 15:
            feedback.append("Average answer")
            correctness.append("partial")
            score += 0.5

        else:
            feedback.append("Good answer")
            correctness.append("correct")
            score += 1

    return {
        "score": round(score, 2),
        "total": len(questions),
        "feedback": feedback,
        "correctness": correctness
    }