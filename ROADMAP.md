# LangChain + LangGraph Mastery Roadmap

A structured curriculum to go from zero to production-ready with LangChain and LangGraph.
Each level builds on the previous. Generate files per level as you go.

---

## Level 1 — Basics (`01_basics/`)
> Goal: Understand how to talk to an LLM and control its behavior.

- `01_hello_langchain.py` — Raw LLM call with `ChatOpenAI`
- `02_prompt_template.py` — `ChatPromptTemplate`, basic LCEL pipe (`prompt | llm`)
- `03_output_parser.py` — `StrOutputParser`, cleaning up LLM responses
- `04_few_shot.py` — `FewShotChatMessagePromptTemplate`, teaching patterns via examples
- `05_chain_of_thought.py` — Prompting the model to reason step-by-step before answering
- `06_message_types.py` — `SystemMessage`, `HumanMessage`, `AIMessage`, simulating multi-turn

---

## Level 2 — Chains (`02_chains/`)
> Goal: Compose LLM calls into pipelines using LCEL.

- `01_lcel_basics.py` — The `|` pipe operator, Runnable contract
- `02_sequential_chain.py` — Output of chain A feeds into chain B
- `03_parallel_chain.py` — `RunnableParallel`, run multiple chains on the same input
- `04_passthrough.py` — `RunnablePassthrough`, carry original input through a chain

---

## Level 3 — Memory (`03_memory/`)
> Goal: Give chains the ability to remember past conversation turns.

- `01_chat_history.py` — Manually managing `HumanMessage`/`AIMessage` history
- `02_conversation_buffer.py` — `ConversationBufferMemory` with a chain
- `03_memory_with_prompt.py` — Injecting memory into `ChatPromptTemplate` with `MessagesPlaceholder`
- `04_trimming_history.py` — Token-aware history trimming to avoid context overflow

---

## Level 4 — Structured Output (`04_structured_output/`)
> Goal: Force LLMs to return typed, validated data instead of free text.

- `01_json_output_parser.py` — `JsonOutputParser`, parsing raw JSON strings
- `02_pydantic_parser.py` — `PydanticOutputParser`, schema-enforced structured output
- `03_with_structured_output.py` — `.with_structured_output()` shorthand on the model
- `04_function_calling.py` — OpenAI function/tool calling under the hood

---

## Level 5 — Tools & Tool Calling (`05_tools/`)
> Goal: Give the LLM the ability to call functions and use external APIs.

- `01_custom_tool.py` — `@tool` decorator, defining a simple custom tool
- `02_tool_calling_chain.py` — Binding tools to a model, parsing `ToolCall` responses
- `03_tool_executor.py` — Executing tool calls and feeding results back to the model
- `04_built_in_tools.py` — Using LangChain built-in tools (DuckDuckGo, Wikipedia, etc.)

---

## Level 6 — Retrieval-Augmented Generation (`06_rag/`)
> Goal: Ground LLM answers in your own documents.

- `01_embeddings.py` — Creating embeddings with `OpenAIEmbeddings`
- `02_vector_store.py` — Storing and querying vectors with FAISS or Chroma
- `03_retriever.py` — Turning a vector store into a `Retriever`
- `04_rag_chain.py` — Full RAG chain: retrieve context → stuff into prompt → generate answer
- `05_contextual_compression.py` — Filtering retrieved chunks to only the relevant parts

---

## Level 7 — Agents (`07_agents/`)
> Goal: Let the LLM decide which tools to call and in what order.

- `01_react_agent.py` — ReAct (Reason + Act) loop with `create_react_agent`
- `02_agent_with_tools.py` — Wiring custom tools into an agent
- `03_agent_executor.py` — `AgentExecutor`, handling tool calls in a loop
- `04_agent_with_memory.py` — Adding conversation memory to an agent

---

## Level 8 — LangGraph Basics (`08_langgraph_basics/`)
> Goal: Understand graph-based agent orchestration with state machines.

- `01_simple_graph.py` — `StateGraph`, nodes, edges, and `END`
- `02_conditional_edges.py` — Branching logic based on state
- `03_state_schema.py` — Defining typed state with `TypedDict`
- `04_graph_with_tools.py` — A tool-calling node inside a graph
- `05_checkpointing.py` — Persisting graph state with `MemorySaver`

---

## Level 9 — LangGraph Advanced (`09_langgraph_advanced/`)
> Goal: Build multi-agent systems and human-in-the-loop workflows.

- `01_multi_agent.py` — Supervisor agent routing to sub-agents
- `02_human_in_the_loop.py` — Pausing graph execution for human approval
- `03_subgraphs.py` — Composing graphs within graphs
- `04_streaming.py` — Streaming tokens and state updates from a graph
- `05_parallel_nodes.py` — Running graph nodes in parallel with `Send`

---

## Level 10 — Production Patterns (`10_production/`)
> Goal: Build observable, deployable, and scalable LangChain/LangGraph apps.

- `01_langsmith_tracing.py` — Tracing and debugging with LangSmith
- `02_streaming_api.py` — Streaming LLM responses over an API (FastAPI example)
- `03_async_chains.py` — `ainvoke`, `astream` for async/concurrent workloads
- `04_caching.py` — LLM response caching with `InMemoryCache` / Redis
- `05_deployment.py` — Deploying a LangGraph agent with LangGraph Platform

---

---

## Projects

Capstone projects that combine multiple levels into real, end-to-end applications.

### Project 1 — CLI Chatbot with Memory (`projects/01_cli_chatbot/`)
> Levels used: 1, 2, 3

A terminal chatbot that holds multi-turn conversations, keeps a rolling buffer of history, and trims old turns when the context gets too long.

- `main.py` — REPL loop, reads user input, prints AI replies
- `memory.py` — `RunnableWithMessageHistory` + `trim_messages` wired together
- `chain.py` — `ChatPromptTemplate` + `ChatOpenAI` + `StrOutputParser`

---

### Project 2 — Structured Data Extractor (`projects/02_data_extractor/`)
> Levels used: 1, 2, 4

Paste any blob of text (email, article, ticket) and get back a clean Pydantic model with the key fields extracted.

- `main.py` — reads input, runs chain, pretty-prints structured result
- `schema.py` — Pydantic models for the target entities
- `chain.py` — `.with_structured_output()` chain with a good extraction prompt

---

### Project 3 — Tool-Using Research Assistant (`projects/03_research_assistant/`)
> Levels used: 1–5

An agent that can search the web, look up Wikipedia, and do basic maths to answer research questions.

- `main.py` — agent loop with streaming output
- `tools.py` — DuckDuckGo search, Wikipedia lookup, calculator
- `agent.py` — ReAct agent with `AgentExecutor`, memory across turns

---

### Project 4 — RAG Document Q&A (`projects/04_rag_qa/`)
> Levels used: 1–4, 6

Drop a PDF or text file in, ask questions about it, get grounded answers with source citations.

- `ingest.py` — load, chunk, embed, and store documents in a FAISS index
- `chain.py` — retriever → context-stuffing prompt → LLM → answer
- `main.py` — CLI interface, shows answer + retrieved chunks

---

### Project 5 — LangGraph Customer Support Agent (`projects/05_support_agent/`)
> Levels used: 1–5, 7, 8

A multi-turn support agent modelled as a LangGraph state machine: classifies the issue, routes to the right handler node, escalates to human review when confidence is low.

- `graph.py` — `StateGraph` with classify → route → respond → escalate nodes
- `tools.py` — lookup_order, check_faq, create_ticket tools
- `main.py` — runs the graph with checkpointing so sessions survive restarts

---



- [ ] Level 1 — Can call an LLM and control prompt structure
- [ ] Level 2 — Can compose multi-step pipelines with LCEL
- [ ] Level 3 — Can build stateful conversations with memory
- [ ] Level 4 — Can extract structured data from LLM output
- [ ] Level 5 — Can give an LLM access to tools and functions
- [ ] Level 6 — Can build a RAG system over custom documents
- [ ] Level 7 — Can build an autonomous agent with tool use
- [ ] Level 8 — Can model agent logic as a LangGraph state machine
- [ ] Level 9 — Can build multi-agent systems with human oversight
- [ ] Level 10 — Can ship a production-grade LangChain/LangGraph app
