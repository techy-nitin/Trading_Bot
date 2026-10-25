# Telegram AI Bot

A Java/Spring Boot application that connects a Telegram bot to a locally running Ollama model. Incoming text messages are sent to the Mistral model, and each prompt/reply pair is saved in MongoDB.

## How it works

1. Telegram delivers a text message to the long-polling bot.
2. `Telegram` passes the message to `Cservice`.
3. `OllamaClient` sends a non-streaming request to `http://localhost:11434/api/generate` with model `mistral`.
4. The model response is returned to Telegram.
5. The message, response and timestamp are stored in MongoDB collection `cHistory`.

The application also exposes a small REST interface for sending a prompt and deleting stored history for a date.

## Technology

- Java 17
- Spring Boot 3.2.2
- Telegram Bots Spring Boot starter 6.8.0
- Spring Web
- Spring Data MongoDB
- Ollama with the Mistral model

## Requirements

- Java 17
- Maven
- A reachable MongoDB instance
- Ollama installed and running locally
- The Mistral model downloaded in Ollama
- A valid Telegram bot token

## Setup

1. Install and start Ollama.
2. Download the model:

   ```bash
   ollama pull mistral
   ```

3. Ensure MongoDB is running and configure Spring Boot's MongoDB URI if the default local configuration is not appropriate.
4. **Rotate the Telegram bot token before running.** The current source contains a hard-coded token in `Telegram.java`. Because the repository is public, treat that token as compromised. Replace the code with a newly generated token and preferably read it from an environment variable; do not commit the replacement token.
5. From the `ChatBot` directory, start the app:

   ```bash
   mvn spring-boot:run
   ```

## REST endpoints

### Send a prompt

`POST /chat`

Request:

```json
{
  "message": "Explain recursion simply"
}
```

Response shape:

```json
{
  "reply": "..."
}
```

### Delete history for a date

`DELETE /chat/history?date=2026-10-25`

The `date` value must use `YYYY-MM-DD`. This endpoint deletes saved records whose timestamp falls within that date.

## Repository layout

```text
Telegram_AI_Bot/
└── ChatBot/
    ├── src/main/java/com/example/ChatBot/
    │   ├── ChatBotApplication.java
    │   ├── Telegram.java
    │   ├── Controller.java
    │   ├── Cservice.java
    │   ├── OllamaClient.java
    │   ├── ChatHistory.java
    │   ├── ChatRepository.java
    │   ├── ChatRequest.java
    │   └── ChatResponse.java
    └── pom.xml
```

## Current limitations and safety

- Each incoming message is sent as a standalone prompt. Stored history is not loaded into the model context, so this is not a persistent conversational-memory implementation.
- The Ollama URL and model name are hard-coded in `OllamaClient`.
- The REST history-deletion endpoint has no authentication or authorization in the current code. Keep this prototype on a trusted development environment until access control is added.
- The existing test is a Spring application-context smoke test, not a full Telegram/Ollama integration test.
