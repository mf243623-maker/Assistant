from llm import get_llm
from prompts import SYSTEM_PROMPT


def ask_medical_question(query, vectorstore):

    results = vectorstore.similarity_search(
        query,
        k=3
    )

    context = "\n\n".join(
        [doc.page_content for doc in results]
    )

    prompt = f"""
Medical Context:
{context}

User Question:
{query}
"""

    client = get_llm()

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content