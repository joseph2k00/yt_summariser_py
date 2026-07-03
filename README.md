# YouTube Q&A Agent

A CLI tool that fetches a YouTube video's transcript and lets you ask natural-language questions about it — powered by a LangChain agent and GPT.

## Demo

```
Enter Youtube Link (or 'exit' to end the session): https://www.youtube.com/watch?v=dQw4w9WgXcQ
Please wait! Fetching transcript...

Enter Question (or 'exit' to end the session): What is the main topic of this video?
The video is about...

Enter Question (or 'exit' to end the session): exit
```

## How It Works

1. **Transcript extraction** — parses the YouTube URL, extracts the video ID, and fetches the full transcript via the `youtube-transcript-api`.
2. **Agent construction** — injects the transcript into a LangChain agent's system prompt, scoping it to only answer questions grounded in the video's content.
3. **Conversational Q&A** — the user can ask unlimited follow-up questions in a REPL-style loop; the agent refuses questions outside the transcript's scope with a clear fallback message.

## Architecture

```
yt_summariser_py/
├── main.py              # CLI entry point and user interaction loop
└── modules/
    ├── Youtube.py       # URL parsing + transcript fetching
    └── Agent.py         # LangChain agent with transcript-grounded system prompt
```

| Module | Responsibility |
|---|---|
| `Youtube` | Handles both `youtube.com/watch?v=` and `youtu.be/` URL formats; fetches and concatenates transcript snippets |
| `Agent` | Wraps a LangChain agent with a constrained system prompt; exposes a single `answer(question)` method |
| `main` | Wires the two modules together; drives the input loop |

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3 |
| LLM Orchestration | LangChain |
| Model | OpenAI GPT |
| Transcript API | `youtube-transcript-api` |
| Config | `python-dotenv` |

## Setup

**1. Clone the repo**
```bash
git clone https://github.com/your-username/yt_summariser_py.git
cd yt_summariser_py
```

**2. Install dependencies**
```bash
pip install langchain youtube-transcript-api python-dotenv
```

**3. Configure environment**
```bash
cp .env.example .env
# Add your OpenAI API key to .env
```

`.env`
```
OPENAI_API_KEY=your_key_here
```

**4. Run**
```bash
python main.py
```

## Key Design Decisions

- **Prompt-level guardrails** — the agent's system prompt explicitly instructs it to respond with `"Sorry! I cannot find it in the video"` for out-of-scope questions, keeping answers grounded in the source material rather than hallucinated.
- **Stateless transcript injection** — the full transcript is passed once at agent construction time, making each session self-contained and avoiding repeated API calls per question.
- **Modular class design** — `Youtube` and `Agent` are decoupled; swapping the transcript source or the underlying LLM requires changing only one class.
