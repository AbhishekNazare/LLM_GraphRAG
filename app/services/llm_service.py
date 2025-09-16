# app/services/llm_service.py

from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline
from sentence_transformers import SentenceTransformer
from app.services.logging_service import log_service


class LLMService:
    def __init__(self, model_name="google/flan-t5-small", device=-1):
        """
        Initialize HuggingFace model + tokenizer for biomedical QA.
        Default: flan-t5-small (lightweight). Replace with clinical models if needed.
        """
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

        # Wrap in pipeline for easier inference
        self.pipe = pipeline(
            "text2text-generation",
            model=self.model,
            tokenizer=self.tokenizer,
            device=device
        )

    def generate(self, query: str, context: str, request_id: str = "") -> str:
        """
        Generate a biomedical answer using ontology facts + EHR context.
        """

        # Instruction-style prompt
        prompt = (
            "You are a biomedical AI assistant helping clinicians.\n"
            "Use the ontology facts and EHR context to provide a natural language explanation.\n"
            "Do not just repeat IDs like OHD:000123; instead, explain their meaning in plain English.\n"
            "If you cannot resolve an ID, describe the relationship clearly.\n\n"
            f"Question: {query}\n\n"
            f"Ontology Facts and Context:\n{context}\n\n"
            "Answer:"
        )

        # Generate answer
        outputs = self.pipe(
            prompt,
            max_new_tokens=256,
            clean_up_tokenization_spaces=True
        )

        raw_answer = outputs[0]["generated_text"]

        # ✅ Extract only the part after "Answer:" to avoid echoing the instructions
        if "Answer:" in raw_answer:
            answer = raw_answer.split("Answer:")[-1].strip()
        else:
            answer = raw_answer.strip()

        # Log for debugging
        log_service.log(
            request_id,
            "LLM",
            {"query": query, "context": context},
            answer
        )

        return answer


# Global instances
llm_service = LLMService()

# ✅ Embedding model for biomedical/dental tasks
embedding_service = SentenceTransformer(
    "pritamdeka/BioBERT-mnli-snli-scinli-scitail-mednli-stsb"
)
