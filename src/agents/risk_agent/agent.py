from __future__ import annotations

from src.agents.shared.llm_client import LLMClient
from src.ml.inference.predict import predict


class RiskAdvisoryAgent:
    def __init__(self):
        self.llm = LLMClient()

    def advise(self, payload: dict, question: str = "") -> dict:
        prediction = predict(payload)
        system_prompt = "You are a financial risk advisory assistant. Explain fraud risk indicators, recommend review/hold/escalation, and avoid giving guaranteed investment returns."
        context = f"Model output: {prediction}\nInput payload: {payload}"
        answer = self.llm.generate(system_prompt, question or "Explain the model output and next action", context)
        return {"prediction": prediction, "agent_answer": answer}
