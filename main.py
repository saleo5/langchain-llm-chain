"""
LangChain con Groq - Cadena Conversacional
Author: Samuel Leonardo Albarracín Vergara
========================================

Implementación de un chatbot conversacional con LangChain.
Usa Groq como proveedor LLM (gratis, sin tarjeta de crédito).
Modelo: llama-3.3-70b-versatile
"""

import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY no está definida. "
        "Crea una cuenta gratuita en https://console.groq.com y genera tu API Key."
    )

def create_model(model_name: str = "llama-3.3-70b-versatile", temperature: float = 0.7) -> ChatGroq:
    return ChatGroq(
        model=model_name,
        temperature=temperature,
        api_key=GROQ_API_KEY,
    )

def create_prompt() -> ChatPromptTemplate:
    return ChatPromptTemplate.from_messages([
        (
            "system",
            "Eres un asistente útil especializado en ingeniería de sistemas. "
            "Responde de forma clara y concisa.",
        ),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}"),
    ])

def create_chain(model: ChatGroq, prompt: ChatPromptTemplate):
    return prompt | model | StrOutputParser()


class ConversationManager:
    def __init__(self):
        self.history: list = []

    def chat(self, chain, user_input: str) -> str:
        response = chain.invoke({
            "history": self.history,
            "input": user_input,
        })

        self.history.append(HumanMessage(content=user_input))
        self.history.append(AIMessage(content=response))

        return response

    def clear(self):
        self.history = []
        print("\n[Historial borrado]\n")


def run_basic_demo(chain, manager: ConversationManager):
    print("\n" + "=" * 60)
    print("  Demo 1: Cadena Básica")
    print("=" * 60)

    questions = [
        "¿Qué es LangChain y para qué sirve?",
        "¿Cuál es la diferencia entre un LLM y un modelo de chat?",
        "Dame un ejemplo de caso de uso de lo que explicaste",
    ]

    for q in questions:
        print(f"\n[Pregunta] {q}")
        answer = manager.chat(chain, q)
        print(f"[Respuesta] {answer}")
        print("-" * 60)


def run_advanced_demo(chain, manager: ConversationManager):
    print("\n" + "=" * 60)
    print("  Demo 2: Ejemplo Avanzado")
    print("=" * 60)

    advanced_prompt = ChatPromptTemplate.from_messages([
        ("system", "Eres un experto en {role}."),
        ("human", "Explica {topic} para un {audience} de forma {style}."),
    ])

    model = create_model()
    advanced_chain = advanced_prompt | model | StrOutputParser()

    result = advanced_chain.invoke({
        "role": "ingeniería de sistemas",
        "topic": "bases de datos vectoriales",
        "audience": "principiante",
        "style": "simple y amigable",
    })

    print(f"\n[Respuesta]\n{result}")
    print("-" * 60)


def run_interactive_mode(chain, manager: ConversationManager):
    print("\n" + "=" * 60)
    print("  Modo Interactivo")
    print("  Escribe 'clear' para borrar historial | 'exit' para salir")
    print("=" * 60 + "\n")

    while True:
        user_input = input("Tú: ").strip()
        if not user_input:
            continue
        if user_input.lower() == "exit":
            print("¡Hasta luego!")
            break
        if user_input.lower() == "clear":
            manager.clear()
            continue

        response = manager.chat(chain, user_input)
        print(f"Asistente: {response}\n")


if __name__ == "__main__":
    print("=" * 60)
    print("  LangChain con Groq")
    print("  Modelo: llama-3.3-70b-versatile")
    print("=" * 60)

    model   = create_model()
    prompt  = create_prompt()
    chain   = create_chain(model, prompt)
    manager = ConversationManager()

    run_basic_demo(chain, manager)

    manager.clear()
    run_advanced_demo(chain, manager)

    manager.clear()
    run_interactive_mode(chain, manager)
