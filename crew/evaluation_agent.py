from evaluation.ragas_eval import evaluate_response


class EvaluationAgent:

    def evaluate(
        self,
        question,
        answer,
        contexts
    ):

        scores = evaluate_response(
            question=question,
            answer=answer,
            contexts=contexts
        )

        return scores