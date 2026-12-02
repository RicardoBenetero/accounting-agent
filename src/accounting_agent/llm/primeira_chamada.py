import argparse
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "pergunta",
        nargs="?",
        default="Classifique a despesa: papel e toner, R$ 480",
    )
    args = parser.parse_args()

    raiz_projeto = Path(__file__).resolve().parents[3]
    load_dotenv(raiz_projeto / ".env")

    if not os.getenv("GROQ_API_KEY"):
        raise SystemExit("Configure GROQ_API_KEY no arquivo .env.")

    llm = ChatGroq(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
        temperature=0.7,
        max_tokens=2048,
        timeout=60,
        max_retries=2,
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", "Você é um contador. Responda em português de forma breve."),
        ("human", "{pergunta}"),
    ])

    chain = prompt | llm
    resposta = chain.invoke({"pergunta": args.pergunta})
    print(resposta.content)


if __name__ == "__main__":
    main()
