# Day 13 – StudyBuddy v0.3: Autonomous AI Agent

## 1. Overview and objective
Build the first autonomous AI Agent in n8n: a Chat Trigger feeding an AI Agent that has a Groq chat model, Simple Memory, a Wikipedia tool and a Calculator tool. The goal is an agent that decides by itself when to look up facts and when to calculate, and remembers the conversation.

- Workflow: **StudyBuddy v0.3 – Autonomous AI Agent** (ID `frdrA3LPMkMCdIwT`, saved, not published)
- The Day 12 workflow was not touched.

## 2. What is an autonomous AI Agent?
An LLM-driven loop. It receives a goal, decides which tool to call (if any), reads the result, and repeats until it can answer. The model chooses the next step at runtime, not the workflow author.

## 3. Basic LLM Chain vs AI Agent
| | Basic LLM Chain | AI Agent |
|---|---|---|
| Flow | One prompt, one model call | Loop: reason, call tool, observe, answer |
| Tools | None | Wikipedia, Calculator, and others |
| Memory | Not built in | Attachable memory sub-node |
| Control | Fixed by the author | Decided by the model |

## 4. Architecture
```
Chat Trigger ──► AI Agent
                   ├─ ai_languageModel ◄─ Groq Chat Model
                   ├─ ai_memory        ◄─ Simple Memory
                   ├─ ai_tool          ◄─ Wikipedia
                   └─ ai_tool          ◄─ Calculator
```

## 5. Groq Chat Model
- Model: `openai/gpt-oss-120b`
- Credential: the existing "Groq account" (`groqApi`), referenced by ID only. No key is stored in the JSON.

## 6. Simple Memory
- Node: Simple Memory (`memoryBufferWindow` v1.4)
- Session ID: "Connected Chat Trigger Node" (`sessionIdType: fromInput`), i.e. the Chat Trigger's `sessionId`
- Context Window Length: 5

## 7. Tools
- **Wikipedia**: background facts, history and dates.
- **Calculator**: arithmetic, so the model does not guess numbers.

## 8. System message
```
You are StudyBuddy, a friendly AI study assistant for beginners.

Rules:
1. Use the Wikipedia tool whenever you need background facts or dates.
2. Always use the Calculator tool for arithmetic instead of guessing.
3. Keep explanations clear, beginner-friendly and under 150 words.
4. End every explanation with one short check-your-understanding question.
```

## 9. Test messages
1. `Hi! Today I am studying attention mechanisms.`
2. `Who introduced the Transformer paper and when?`
3. `If an attention matrix is 512 by 512, how many cells is that?`
4. `What topic did I say I am studying today?`

## 10. Actual results
The verified run used the built-in n8n chat, one session (`fc3addf1624b45cb93a9558ae0763d8c`), executions 16–19, all status `success`, no node errors.

Note: the messages were sent in the order Test 1, Test 3, Test 4, Test 2 (Test 2 was sent last). Each test ran in the same session, and memory was still confirmed by the logs.

| Test | Execution | Message | Result |
|---|---|---|---|
| 1 | 16 | Hi! Today I am studying attention mechanisms | The agent explained attention mechanisms (Wikipedia node ran) and ended with a check question. The reply was longer than the 150-word rule. |
| 3 | 17 | 512 by 512 cells | **Calculator** was called with `512*512` and returned `262144`. Answer: 262,144. |
| 4 | 18 | What topic did I say I am studying today? | "You mentioned that you are studying attention mechanisms today." No tool ran. Simple Memory loaded the session history containing the Test 1 message. |
| 2 | 19 | Who introduced the Transformer paper and when? | Correct: "Attention Is All You Need", eight Google researchers, June 2017, NeurIPS 2017. **Wikipedia** was called (no error) but the page returned was "Attention deficit hyperactivity disorder", which is irrelevant. The correct answer came from the model's own knowledge, not from that tool result. |

Earlier API-triggered runs (executions 5–8) could not test memory, because that harness assigned a new session ID each run. They did show Wikipedia returning "Attention Is All You Need" (execution 6) and Calculator returning `262144` (execution 7).

Other observations from earlier chat attempts: Wikipedia returned "Network response was not ok" in executions 11, 14 and 15, and Groq returned a 429 rate limit (10 requests/minute on the free tier) in execution 15.

## 11. Execution-log observations
- Chat Trigger, Simple Memory, Groq Chat Model and AI Agent ran in every execution 16–19.
- Calculator ran only in execution 17 (arithmetic) and returned `262144`.
- Wikipedia ran in executions 16 and 19. In 19 the retrieved page was wrong, so tool use is confirmed but retrieval quality was not.
- Execution 18 (memory test): no tool ran, and Simple Memory's `chatHistory` contained the Test 1 message and the Test 3 tool call and answer.
- The tool was chosen by the model each time. Nothing in the workflow routes questions to a tool.

## 12. Key learnings
- The agent picks tools per question: arithmetic went to Calculator, and background questions to Wikipedia.
- Simple Memory is keyed by the Chat Trigger session ID. A new chat means a new session and no memory.
- Testing memory needs a real chat session. API-triggered runs got a new session each time.
- Tool use in the log does not mean the tool was useful. Wikipedia can error or return the wrong page, and the model may then answer from its own knowledge.
- Free-tier Groq limits (10 requests/min) can break multi-step agent runs.
- The model did not always obey the 150-word rule.

## 13. Python fixed workflows vs autonomous agents
| Python fixed workflow | Autonomous agent |
|---|---|
| Steps decided in code | Steps chosen by the LLM at runtime |
| Deterministic and easy to test | Flexible but less predictable |
| Adding a capability means new code paths | Adding a capability means attaching a tool |
| Good for known pipelines | Good for open-ended questions |

## 14. Progress
Day 13 of 14 completed: **13/14 (93%)**.
