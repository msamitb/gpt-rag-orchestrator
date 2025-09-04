import logging
from semantic_kernel.functions import kernel_function

class QuestionClassifierNative:
    @kernel_function(
        description="Classifies the question as HR or IT domain.",
        name="QuestionClassifierNative"
    )
    async def QuestionClassifierNative(self, question: str) -> str:
        logging.info(f"[QuestionClassifierNative] Received question: {question}")
        hr_keywords = ["leave", "policy", "benefit", "salary", "vacation", "employee"]
        it_keywords = ["network", "security", "guidelines", "server", "IT", "system"]
        q = question.lower()
        logging.debug(f"[QuestionClassifierNative] Lowercased question: {q}")
        if any(word in q for word in hr_keywords):
            logging.info(f"[QuestionClassifierNative] Classified as HR domain.")
            return "HR"
        if any(word in q for word in it_keywords):
            logging.info(f"[QuestionClassifierNative] Classified as IT domain.")
            return "IT"
        logging.warning(f"[QuestionClassifierNative] Could not classify domain. Returning 'Unknown'.")
        return "Unknown"
