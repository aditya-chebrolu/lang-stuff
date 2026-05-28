# GenAI and Agentic AI Project Ladder

Use this as a progressive project roadmap for learning practical GenAI, LangChain, LangGraph, RAG, tool calling, and agentic AI systems. The goal is not to build many demos quickly. The goal is to build increasingly realistic systems where each project teaches one new capability and reinforces earlier ones.

Each project includes:

- **Core idea**: what to build
- **Skills practiced**: what you should learn
- **Minimum version**: the smallest useful implementation
- **Stretch version**: how to make it more realistic
- **Done when**: concrete completion criteria

---

## How to Use This Roadmap

1. Build projects in order.
2. Keep each project in its own folder under `projects/`.
3. Write a short `README.md` for every project explaining setup, usage, architecture, and limitations.
4. Add tests when the project has parsing, routing, retrieval, tools, or graph logic.
5. Keep a small evaluation set for every project once you reach RAG and agents.

Suggested folder layout:

```text
projects/
  01_prompt_lab/
  02_structured_extractor/
  03_memory_chatbot/
  ...
```

---

# Beginner Projects

These projects focus on prompts, chains, structured output, memory, and basic tool use.

## 1. Prompt Playground CLI

**Core idea:** Build a CLI where you can try different system prompts, user prompts, temperatures, and output parsers.

**Skills practiced:**

- Basic LLM calls
- Prompt templates
- Model parameters
- Output parsing
- Comparing prompt behavior

**Minimum version:**

- User enters a task.
- CLI lets you choose from 3 predefined system prompts.
- App prints the model response.

**Stretch version:**

- Save prompt experiments to JSON.
- Compare multiple prompts side by side.
- Track latency and token usage.
- Add a simple score field where you rate each response.

**Done when:**

- You can quickly test prompt variants from the terminal.
- You can explain how system prompts, examples, and model parameters affect output.

---

## 2. Structured Data Extractor

**Core idea:** Paste messy text and extract clean structured data into a Pydantic model.

Example inputs:

- Emails
- Receipts
- Support tickets
- Meeting notes
- Job descriptions

**Skills practiced:**

- Structured output
- Pydantic schemas
- Validation
- Prompt constraints
- Error handling

**Minimum version:**

- Define one schema, such as `Contact`, `Invoice`, or `SupportTicket`.
- Feed raw text into the model.
- Return validated JSON.

**Stretch version:**

- Support multiple schemas.
- Add retry logic when validation fails.
- Save extracted records to CSV or SQLite.
- Add confidence fields and missing-data handling.

**Done when:**

- Invalid or incomplete input does not crash the app.
- The output always conforms to your schema.

---

## 3. Memory Chatbot

**Core idea:** Build a terminal chatbot that remembers conversation history.

**Skills practiced:**

- Message history
- Conversation memory
- Context-window management
- History trimming
- Stateful chat interfaces

**Minimum version:**

- REPL-style chat loop.
- Store user and assistant messages in memory.
- Inject previous messages into each call.

**Stretch version:**

- Add token-aware trimming.
- Save sessions to disk.
- Let users resume old conversations.
- Add a `/summary` command that summarizes the conversation so far.

**Done when:**

- The chatbot remembers earlier user preferences.
- Long conversations do not exceed the context window.

---

## 4. Function Calling Calculator

**Core idea:** Build an assistant that decides when to call local Python functions instead of guessing.

**Skills practiced:**

- Tool definitions
- Tool calling
- Tool result handling
- Separating model reasoning from deterministic computation

**Minimum version:**

- Add tools for arithmetic, unit conversion, and date differences.
- Let the model choose the right tool.
- Feed tool results back to the model for final answers.

**Stretch version:**

- Add input validation for each tool.
- Log every tool call.
- Add tests for tool schemas.
- Add a "no tool needed" path.

**Done when:**

- The assistant uses tools for exact answers and avoids hallucinating calculations.

---

# Lower Intermediate Projects

These projects introduce retrieval, search, multi-step workflows, and simple agents.

## 5. Personal Notes RAG

**Core idea:** Build a question-answering system over your own notes or markdown files.

**Skills practiced:**

- Document loading
- Chunking
- Embeddings
- Vector stores
- Retrieval
- Grounded answering

**Minimum version:**

- Load `.md` or `.txt` files from a folder.
- Chunk and embed them.
- Ask questions and return answers with source filenames.

**Stretch version:**

- Add source snippets.
- Add metadata filters.
- Add re-ranking or contextual compression.
- Add an evaluation set of 20 questions.

**Done when:**

- Answers cite the files they came from.
- The system says it does not know when retrieval is weak.

---

## 6. Research Assistant With Tools

**Core idea:** Build a CLI assistant that can search, summarize, compare sources, and produce a cited brief.

**Skills practiced:**

- Web search tools
- Multi-step chains
- Source summarization
- Citation handling
- Tool-using agents

**Minimum version:**

- User asks a research question.
- Assistant searches the web.
- Assistant summarizes 3-5 results.
- Assistant writes a final answer with links.

**Stretch version:**

- Add source quality scoring.
- Separate search, reading, synthesis, and critique steps.
- Add a "claim checker" pass.
- Export the final brief to markdown.

**Done when:**

- The assistant does not invent sources.
- Every important claim is tied to a source.

---

## 7. Support Ticket Classifier and Router

**Core idea:** Classify support tickets, extract fields, and route them to the right queue.

**Skills practiced:**

- Classification
- Structured extraction
- Routing logic
- Confidence thresholds
- Human escalation

**Minimum version:**

- Input: raw support ticket text.
- Output: category, priority, summary, sentiment, and suggested queue.
- Route low-confidence tickets to `human_review`.

**Stretch version:**

- Add few-shot examples.
- Add a fake CRM lookup tool.
- Generate a draft support response.
- Track classification accuracy on a small labeled dataset.

**Done when:**

- You can run a batch of tickets and inspect routing decisions.
- Low-confidence or ambiguous cases are handled explicitly.

---

## 8. SQL Analyst Assistant

**Core idea:** Build an assistant that answers questions about a small database by generating and checking SQL.

**Skills practiced:**

- Text-to-SQL
- Tool calling
- Query validation
- Database introspection
- Guardrails

**Minimum version:**

- Use SQLite with a small dataset.
- Expose a read-only query tool.
- Ask natural-language questions and return answers.

**Stretch version:**

- Add a schema-inspection tool.
- Reject destructive SQL.
- Show generated SQL before execution.
- Add a query critique step before running SQL.

**Done when:**

- The assistant can answer database questions without modifying data.
- Unsafe queries are blocked.

---

# Intermediate Projects

These projects move from chains to agentic workflows with state, planning, retries, and graph orchestration.

## 9. LangGraph Customer Support Agent

**Core idea:** Model a support workflow as a graph with classification, retrieval, tool use, and escalation.

**Skills practiced:**

- LangGraph state
- Conditional edges
- Tool nodes
- Checkpointing
- Human-in-the-loop workflows

**Minimum version:**

- Nodes: classify issue, retrieve FAQ context, call tool, draft response, escalate if needed.
- Use conditional routing based on category and confidence.
- Store state between turns.

**Stretch version:**

- Add approval before sending a response.
- Add conversation memory.
- Add separate handlers for billing, technical, and account issues.
- Stream graph events to the terminal.

**Done when:**

- You can trace how a ticket moves through the graph.
- Human approval is required for risky or low-confidence responses.

---

## 10. Agentic Code Review Assistant

**Core idea:** Build an assistant that reviews local code changes and produces actionable findings.

**Skills practiced:**

- File inspection
- Diff analysis
- Tool-using workflows
- Structured review output
- Ranking findings by severity

**Minimum version:**

- Read `git diff`.
- Identify risky changes.
- Output findings with file, line, severity, and explanation.

**Stretch version:**

- Add language-specific checks.
- Run tests or linters as tools.
- Add a second-pass reviewer that critiques the first review.
- Store recurring project rules in a local config file.

**Done when:**

- The assistant prioritizes real bugs over style comments.
- Findings include enough context to act on them.

---

## 11. Multi-Step Travel Planner

**Core idea:** Build a planner that gathers constraints, researches options, compares trade-offs, and produces an itinerary.

**Skills practiced:**

- Planning loops
- Tool use
- Structured intermediate state
- User preference memory
- Final synthesis

**Minimum version:**

- Ask for destination, dates, budget, and preferences.
- Generate a day-by-day itinerary.
- Include assumptions and trade-offs.

**Stretch version:**

- Add tools for weather, search, maps, or cost lookup.
- Add a critique-and-revise step.
- Persist traveler preferences.
- Export itinerary to markdown or calendar-style JSON.

**Done when:**

- The planner asks for missing critical constraints.
- The final plan is internally consistent and budget-aware.

---

## 12. Document Review and Redlining Assistant

**Core idea:** Upload or paste a policy, contract, or proposal and have the assistant summarize risks and suggest edits.

**Skills practiced:**

- Long-document chunking
- Retrieval over sections
- Structured risk extraction
- Grounded summaries
- Revision suggestions

**Minimum version:**

- Input a markdown or text document.
- Extract key obligations, risks, dates, and unclear clauses.
- Produce a review memo.

**Stretch version:**

- Add section-level citations.
- Generate alternative wording.
- Add a severity rubric.
- Compare two versions of a document.

**Done when:**

- Every risk points back to a specific section.
- The assistant separates facts from suggestions.

---

# Upper Intermediate Projects

These projects focus on multi-agent systems, evaluation, observability, and reliability.

## 13. Debate-Based Answer Verifier

**Core idea:** Build a system where one agent answers, another criticizes, and a final judge produces the final response.

**Skills practiced:**

- Multi-agent patterns
- Critique loops
- Answer verification
- State management
- Evaluation

**Minimum version:**

- Agent A answers the question.
- Agent B finds weaknesses or missing evidence.
- Judge agent writes the final answer.

**Stretch version:**

- Add retrieval for evidence.
- Add confidence scoring.
- Run multiple debate rounds.
- Track whether critique improves answer quality.

**Done when:**

- The final answer is better grounded than the initial answer.
- The judge can reject unsupported claims.

---

## 14. Agent Evaluation Harness

**Core idea:** Build a reusable harness for testing prompts, chains, RAG systems, and agents.

**Skills practiced:**

- Test set design
- Automated evaluation
- Regression testing
- Metrics
- Failure analysis

**Minimum version:**

- Define test cases in JSON or YAML.
- Run your system against each test case.
- Save actual output and pass/fail notes.

**Stretch version:**

- Add LLM-as-judge evaluation.
- Add retrieval metrics for RAG.
- Add latency and cost tracking.
- Compare two versions of a chain or agent.

**Done when:**

- You can change a prompt and immediately see whether quality improved or regressed.

---

## 15. Autonomous Research Workflow

**Core idea:** Build a LangGraph workflow that researches a topic, plans subtasks, gathers sources, synthesizes findings, and writes a report.

**Skills practiced:**

- Agent planning
- Task decomposition
- Search and retrieval
- Multi-node graphs
- State checkpoints
- Report generation

**Minimum version:**

- Planner creates research questions.
- Search node gathers sources.
- Summarizer node extracts relevant notes.
- Writer node produces a report.

**Stretch version:**

- Add source deduplication.
- Add a verifier node.
- Add human approval before final writing.
- Stream progress events.

**Done when:**

- The workflow can be interrupted, inspected, and resumed.
- The final report includes cited sources and open questions.

---

## 16. Personal Knowledge Agent

**Core idea:** Build an agent that can search your notes, remember preferences, and perform actions like creating summaries or study plans.

**Skills practiced:**

- RAG
- Memory
- Tool calling
- Long-term user profile
- Agent routing

**Minimum version:**

- Search personal notes.
- Answer questions with citations.
- Remember stable user preferences in a local file.

**Stretch version:**

- Add tools to create new notes.
- Add daily review generation.
- Add topic clustering.
- Add permission checks before writing files.

**Done when:**

- The agent can distinguish between facts from your notes and preferences from memory.
- Write actions require explicit confirmation.

---

# Advanced Projects

These projects resemble real production agentic systems.

## 17. Production RAG API

**Core idea:** Turn a RAG system into a deployable API with ingestion, querying, evaluation, and observability.

**Skills practiced:**

- FastAPI
- Async LLM calls
- Background ingestion
- Vector database design
- Caching
- Tracing
- Evaluation

**Minimum version:**

- `POST /ingest` for documents.
- `POST /query` for grounded answers.
- Return answer, citations, retrieved chunks, and confidence.

**Stretch version:**

- Add user/project namespaces.
- Add streaming responses.
- Add LangSmith tracing.
- Add Redis caching.
- Add automated evals in CI.

**Done when:**

- The API can ingest new documents and answer questions reliably.
- You can inspect traces for slow or bad responses.

---

## 18. Human-in-the-Loop Operations Agent

**Core idea:** Build an agent that can perform operational tasks but pauses for approval before risky actions.

Example domain ideas:

- Refund processing
- DevOps runbook assistant
- CRM update assistant
- Internal IT support agent

**Skills practiced:**

- Permission boundaries
- Human approvals
- Tool safety
- Audit logs
- Graph checkpoints

**Minimum version:**

- Agent can inspect state and recommend an action.
- Agent must ask for approval before mutation.
- Every action is logged.

**Stretch version:**

- Add role-based permissions.
- Add dry-run mode.
- Add rollback instructions.
- Add a dashboard or CLI for pending approvals.

**Done when:**

- No destructive or external action can happen without explicit approval.
- The audit log explains what happened and why.

---

## 19. Multi-Agent Software Delivery System

**Core idea:** Build a system where specialized agents collaborate on a software task.

Possible agents:

- Planner
- Implementer
- Test writer
- Reviewer
- Documentation writer

**Skills practiced:**

- Multi-agent coordination
- Task decomposition
- Code editing tools
- Test execution
- Review loops
- Conflict resolution

**Minimum version:**

- User gives a small coding task.
- Planner breaks it down.
- Implementer edits files.
- Tester runs checks.
- Reviewer reports issues.

**Stretch version:**

- Add isolated workspaces.
- Add patch review before applying changes.
- Add retry loops for failing tests.
- Add project-specific coding rules.

**Done when:**

- The system can complete a small feature with tests.
- Review feedback changes the final patch.

---

## 20. Agentic Data Analysis Platform

**Core idea:** Build an assistant that can inspect datasets, ask clarifying questions, generate analysis plans, run code, and explain results.

**Skills practiced:**

- Tool-using agents
- Python execution
- Data validation
- Chart generation
- Insight synthesis
- Safety constraints

**Minimum version:**

- Load CSV files.
- Summarize columns and missing data.
- Answer natural-language questions by running Python.
- Return tables or charts.

**Stretch version:**

- Add notebook export.
- Add hypothesis generation.
- Add automatic chart selection.
- Add guardrails for large files and unsafe code.

**Done when:**

- The assistant can explain exactly what code it ran.
- Numeric answers are backed by reproducible computations.

---

## 21. Long-Running Goal-Oriented Agent

**Core idea:** Build an agent that can work toward a larger goal across multiple sessions using memory, plans, tools, and checkpoints.

Example goals:

- "Prepare a weekly AI research digest."
- "Track competitors and summarize changes."
- "Maintain a personal learning plan."
- "Monitor open issues and suggest fixes."

**Skills practiced:**

- Persistent state
- Task scheduling
- Memory management
- Planning and replanning
- Monitoring
- Human review

**Minimum version:**

- Store goals, tasks, status, and notes locally.
- Resume from previous state.
- Produce a progress report each run.

**Stretch version:**

- Add recurring automation.
- Add notifications.
- Add priority scoring.
- Add stale-task detection.
- Add human approval for new tasks.

**Done when:**

- The agent can stop and resume without losing context.
- You can inspect its state and understand its next action.

---

# Capstone Projects

Choose one capstone after completing several advanced projects.

## Capstone A. AI Learning Coach

Build a coach that tracks what you are learning, generates exercises, evaluates your answers, retrieves notes, and updates a learning plan.

Key systems:

- RAG over your notes
- Long-term memory
- Exercise generation
- Answer grading
- Progress tracking
- Weekly review reports

---

## Capstone B. Company Knowledge and Support Agent

Build a realistic internal support agent that answers employee questions, searches docs, escalates unknowns, and drafts support tickets.

Key systems:

- Document ingestion
- RAG with citations
- Ticket classification
- Tool calling
- Human-in-the-loop escalation
- Evaluation harness
- Observability

---

## Capstone C. Agentic Research Lab

Build a research system that plans investigations, gathers sources, verifies claims, writes reports, and keeps a searchable research archive.

Key systems:

- Multi-agent research workflow
- Source search and deduplication
- Claim verification
- Report writing
- Persistent memory
- Evaluation and trace inspection

---

# Recommended Learning Sequence

## Phase 1: Foundations

- Project 1: Prompt Playground CLI
- Project 2: Structured Data Extractor
- Project 3: Memory Chatbot
- Project 4: Function Calling Calculator

## Phase 2: Grounding and Tools

- Project 5: Personal Notes RAG
- Project 6: Research Assistant With Tools
- Project 7: Support Ticket Classifier and Router
- Project 8: SQL Analyst Assistant

## Phase 3: Agentic Workflows

- Project 9: LangGraph Customer Support Agent
- Project 10: Agentic Code Review Assistant
- Project 11: Multi-Step Travel Planner
- Project 12: Document Review and Redlining Assistant

## Phase 4: Reliability

- Project 13: Debate-Based Answer Verifier
- Project 14: Agent Evaluation Harness
- Project 15: Autonomous Research Workflow
- Project 16: Personal Knowledge Agent

## Phase 5: Production Systems

- Project 17: Production RAG API
- Project 18: Human-in-the-Loop Operations Agent
- Project 19: Multi-Agent Software Delivery System
- Project 20: Agentic Data Analysis Platform
- Project 21: Long-Running Goal-Oriented Agent

---

# What to Track for Every Project

For each project, maintain a short project log:

```markdown
## Project Log

- Date started:
- Date completed:
- Main concept learned:
- Hardest bug:
- Biggest design mistake:
- What I would improve next:
- Evaluation examples:
```

Also track:

- Prompt versions
- Tool schemas
- Failure cases
- Latency
- Cost
- Model used
- Evaluation examples
- Known limitations

---

# Suggested Evaluation Questions

Use these as a starting point when testing your systems.

## For RAG

- Does the answer cite the correct source?
- Does the system refuse when the answer is not in the documents?
- Does changing chunk size affect answer quality?
- Are retrieved chunks actually relevant?

## For Agents

- Did the agent choose the right tool?
- Did it call tools in a sensible order?
- Did it stop when the task was complete?
- Did it ask for help when required information was missing?
- Did it avoid unsafe actions?

## For Multi-Agent Systems

- Does each agent have a clear responsibility?
- Is the final answer better than a single-agent answer?
- Can the system recover from a bad intermediate answer?
- Are conflicts between agents resolved explicitly?

## For Production Systems

- Can you trace every model call?
- Can you reproduce a bad answer?
- Can you evaluate changes before deploying them?
- Are tool permissions explicit?
- Are human approvals required for risky actions?

---

# Final Target

By the end of this roadmap, you should be able to build:

- Prompt-based LLM apps
- Structured extraction pipelines
- RAG systems with citations
- Tool-using assistants
- LangGraph workflows
- Human-in-the-loop agents
- Multi-agent systems
- Evaluation harnesses
- Production-ready GenAI APIs
- Long-running agentic systems with memory and checkpoints

