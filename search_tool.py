"""החיפוש במסמכים. משותף לשתי הגרסאות, ומשתמש ב-RAG הקיים (LlamaIndex + ChromaDB)."""
import config
from rag import NO_ANSWER, load_index

QUESTION = "כמה היעדרויות מותר?"  # שאלת ברירת המחדל

INSTRUCTIONS = f"""אתה עוזר של מוסד הלימודים "נתיבות", ועונה לתלמידות ולהורים על סמך מסמכי המוסד בלבד.
1. לפני כל תשובה, חפש במסמכים בעזרת search_docs. אם לא מצאת, נסה לחפש שוב בניסוח אחר.
2. ענה רק לפי מה שמצאת. אל תשתמש בידע כללי ואל תנחש.
3. אם התשובה לא מופיעה במסמכים, ענה בדיוק: "{NO_ANSWER}"
4. ענה בקצרה ובבהירות, בלי לציין שמות קבצים."""

_retriever = load_index().as_retriever(similarity_top_k=config.TOP_K)


def search(query: str) -> str:
    print(f"  [search_docs] {query}")
    return "\n\n---\n\n".join(node.get_content() for node in _retriever.retrieve(query))
