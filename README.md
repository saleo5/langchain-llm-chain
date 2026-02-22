# LangChain con Groq - Cadena Conversacional
## Samuel Leonardo Albarracin Vergara

> Proyecto de Introducción a RAGs  
> Escuela Colombiana de Ingeniería Julio Garavito

## ¿Qué es este proyecto?

Básicamente, es un chatbot que usa LangChain para comunicarse con el modelo Llama 3.3 de Groq. La idea es aprender cómo funcionan las cadenas de lenguaje y cómo se puede mantener una conversación con histórico usando LangChain.

Lo mejor de todo: **es totalmente gratis** usando Groq, sin necesidad de tarjeta de crédito.  
**Modelo:** `llama-3.3-70b-versatile` (LLaMA 3.3 70B de Meta en la infraestructura de Groq).  

El laboratorio pedía usar OpenAI, pero al revisar los requisitos vi que necesitaba una tarjeta de crédito para obtener la API key. Buscando alternativas gratuitas que funcionaran con LangChain, encontré Groq.

Groq permite usar modelos de lenguaje de alta calidad como LLaMA 3.3 de Meta sin tarjeta de crédito ni configuraciones complicadas. Además, la integración con LangChain es casi igual a la de OpenAI: solo cambia el nombre de la clase (ChatGroq en vez de ChatOpenAI) y el modelo. El resto del código, la lógica de la cadena, el historial y los prompts funcionan igual.

En la práctica, esta decisión no afecta el aprendizaje del laboratorio, porque los conceptos de cadenas, prompts y LCEL son los mismos sin importar el proveedor.

---

## Cómo funciona

El proyecto tiene una arquitectura bastante simple:

1. El usuario escribe algo
2. Se arma un prompt con el historial de la conversación
3. Se envía a Groq (Llama 3.3)
4. Se recibe la respuesta
5. Se guarda en el historial para las próximas preguntas

Así se mantiene una conversación como la que tendrías con ChatGPT, pero sin salir de tu máquina y sin gastar dinero.

### Lo que use

- **ChatGroq**: Conecta con la API de Groq
- **ChatPromptTemplate**: Organiza el sistema, el historial y lo que el usuario pregunta
- **MessagesPlaceholder**: Inyecta el historial anterior
- **StrOutputParser**: Convierte la salida del modelo a texto plano
- **ConversationManager**: Guarda los mensajes previos

---

## Instalación

### Requisitos previos

- Python 3.8 o superior
- Una cuenta gratuita en Groq (toma 1 minuto): [console.groq.com](https://console.groq.com)

### Pasos

**1. Clonar/descargar el proyecto**

```bash
git clone https://github.com/tu_usuario/arep4.git
cd arep4
```

**2. Crear el ambiente virtual**

En Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

En Mac/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

**3. Instalar las dependencias**

```bash
pip install -r requirements.txt
```

**4. Configurar la key de la API**

Para obtener la clave:
1. Ve a [https://console.groq.com](https://console.groq.com)
2. Regístrate con Google o GitHub (no pide tarjeta de crédito)
3. Ve a **API Keys** y crea una nueva
4. Copia la clave (comienza con `gsk_`)

---

## Cómo usarlo

Solo ejecuta:

```bash
python main.py
```

El programa ejecuta tres demos automáticamente:

1. **Demo 1 – Cadena Básica**: El modelo responde 3 preguntas predefinidas
2. **Demo 2 – Más avanzado**: Un prompt más complejo con variables
3. **Modo interactivo**: Puedes chatear libre con el modelo

### Comandos en modo interactivo

| Comando | Qué hace |
|---|---|
| Escribe lo que quieras | Envíalo al modelo |
| `clear` | Borra el historial |
| `exit` | Salir |

---

## Ejemplo de salida

```
============================================================
  LangChain LLM Chain Tutorial
  Provider: Groq (llama-3.3-70b-versatile)
============================================================

[Question] What is LangChain used for?
[Answer]   LangChain es un framework que facilita trabajar con modelos
           de lenguaje. Permite encadenar operaciones, mantener historial
           de conversaciones y conectar diferentes APIs...
------------------------------------------------------------

[Question] Can you explain vector databases?
[Answer]   Las bases de datos vectoriales almacenan representaciones
           numéricas (embeddings) de documentos...
------------------------------------------------------------
```

---

## Dependencias

Las librerías que se usan:

- **langchain** (0.3.14): El framework base
- **langchain-groq** (0.2.4): La integración con Groq
- **langchain-core** (0.3.29): Las herramientas principales
- **python-dotenv** (1.0.1): Para manejar variables de entorno

---

## Estructura del proyecto

```
arep4/
├── main.py           # El código principal
├── requirements.txt  # Dependencias
├── .env.example      # Ejemplo de variables (copiar a .env)
└── README.md         # Este archivo
```

---

## Referencias

- [LangChain Documentation](https://python.langchain.com)
- [Groq API](https://console.groq.com)
- [LangChain + Groq Integration](https://python.langchain.com/docs/integrations/chat/groq/)
