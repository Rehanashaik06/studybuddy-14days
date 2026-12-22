# Day 1: What is an AI agent?

**Agent vs chatbot, in my words:** A chatbot mainly replies to questions. An AI agent can decide what actions to take, use tools and follow steps to achieve a goal.

**My circles (each one sits inside the previous one):**
- AI: chess-playing programs and rule-based expert systems.
- Machine learning: email spam filters and house price prediction.
- Deep learning: face recognition and speech recognition.
- Generative AI: ChatGPT generating text and DALL-E generating images.

**How an LLM works:** A language model predicts the next token, which can be a word or part of a word, one token at a time. Models are commonly pre-trained on large amounts of text, instruction-tuned to follow requests, and sometimes aligned using human feedback, such as RLHF.

**Same question, asked twice:**
I asked: "Give me three creative names for an AI learning assistant."
- Answer 1: Learnova, Mentora AI, CurioMind.
- Answer 2: Learnova AI, Mentora AI, CogniBloom.
- What changed: Mentora AI appeared in both, Learnova changed slightly, and CurioMind was replaced by CogniBloom. The wording and suggestions differed even though the question stayed the same.

**Hallucination test:**
Prompt: "What technical events were held at RGMCET Nandyal on December 18, 2026? Provide official sources."

Chatbot response: It identified the ECE department's Silicon Pathway: RTL to GDSII with Cadence programme, scheduled for December 15–19, 2026, and described December 18 as day four.

Verification: On December 22, 2026, the official RGMCET notifications board confirmed the programme and its dates. It also listed two IEEE guest lectures scheduled for December 18, one on IoT sensors and communication protocols and another on power electronics for electric vehicles.

Result: The programme was real as an announced event, but the answer omitted two other scheduled events. I did not catch a confirmed hallucination. The announcements establish the schedule, not independent proof that every event actually took place.

Sources: [RGMCET notifications](https://rgmcet.edu.in/) and [ECE department](https://www.rgmcet.edu.in/department-of-ece.php).

**My takeaway:** AI assistants can give confident-sounding answers, so I need to verify specific facts and sources instead of assuming the answer is correct.
