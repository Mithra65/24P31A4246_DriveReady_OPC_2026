# Day 3: Your First Agent, Agent Fundamentals & LangChain

**Drive Ready – AI Agents | One Person Company (OPC) Initiative**  
**Department of Technical Training, Aditya University**

## Overview

Day 3 introduces the difference between a chatbot and an AI agent. It explains the four main parts of an agent—brain, instructions, tools, and memory—and the agent loop: think, act, observe, and repeat.

The implementation rebuilds the **Sweet Crumbs Home Bakery** assistant using LangChain. It covers chat models, prompt templates, chains, output parsing, and basic testing with a `tests.csv` file. The objective is to understand how LangChain provides reusable building blocks for LLM applications and how to decide when an agent is actually needed.

## Tasks & Implementations

### 1. Chatbot vs AI Agent

**Concept:** Understanding the difference between a system that only answers questions and one that can take actions to achieve a goal.

**Implementation:**
- Compare a chatbot response with an agent handling a request such as "Cancel my order".
- Identify the actions an agent may need to perform: look up an order, call a cancellation function, check the result, and respond.
- Understand that tools and the ability to choose the next step are what make the system agentic.

**Expected Learning:**
- A chatbot mainly responds with text.
- An agent is given a goal and can take actions using tools.
- The same LLM can be used in a chatbot or an agent; the application design and tool access make the difference.

### 2. The Four Parts of an Agent

**Concept:** Understanding the basic components required to build an AI agent.

**Implementation:**
- Identify the LLM as the agent's brain.
- Define instructions through a system prompt.
- Provide tools as functions the agent can call.
- Maintain memory using conversation history.

**Expected Learning:**
- Brain = LLM.
- Instructions = role, rules, facts, and response format.
- Tools = functions for actions such as looking up information or saving data.
- Memory = information from earlier interactions.
- Without tools, an agent can only talk; without instructions it may guess; without memory it may forget context.

### 3. The Agent Loop – Think, Act, Observe, Repeat

**Concept:** Understanding how an agent decides what to do and uses tool results to continue its task.

**Implementation:**
- Give the agent a goal, such as calculating the price of three eggless plum cakes.
- Let the model decide whether a tool is needed.
- Let the Python application execute the requested tool.
- Return the tool result to the model.
- Continue until the model produces a final answer or a safety limit is reached.

**Expected Learning:**
- Understand the ReAct (Reason + Act) pattern.
- The model requests a tool call; the application actually runs the function.
- The agent observes the result and decides what to do next.
- A limit on the number of rounds helps prevent endless loops.

### 4. Three Levels of AI & Choosing the Right Approach

**Concept:** Comparing traditional software, generative AI, and agentic AI.

**Implementation:**
- Identify fixed-rule tasks, such as calculating GST, that should use normal Python code.
- Identify one-time content generation tasks, such as drafting a festival post, that can use one LLM call.
- Identify open-ended tasks that require decisions and tools, such as handling an unclear customer order, that may need an agent.
- Choose the simplest approach that can complete each task.

**Expected Learning:**
- Traditional software follows fixed rules.
- Generative AI creates content.
- Agentic AI can plan and take actions.
- Agents add cost, latency, and risk, so they should only be used when their flexibility is useful.

### 5. LangChain – Model Integration & Reusable Components

**Concept:** Understanding how LangChain simplifies the development of LLM applications.

**Implementation:**
- Install `langchain` and `langchain-groq`.
- Connect to a Groq-supported chat model using `ChatGroq`.
- Compare a direct API call with the LangChain model interface.
- Use `llm.invoke()` to send a message and receive a model response.

**Expected Learning:**
- LangChain is a Python framework/library, not an AI model.
- It provides a common interface for different models and reusable components for prompts, tools, memory, and agents.
- Switching model providers can require changing the model integration, model name, and API key rather than rewriting the whole application.

### 6. Prompt Templates, Chains & Output Parsing

**Concept:** Creating reusable prompts and connecting multiple processing steps.

**Implementation:**
- Create a prompt using `ChatPromptTemplate.from_messages()`.
- Add placeholders such as `{business}` and `{question}`.
- Create a chain using `prompt | llm | StrOutputParser()`.
- Run the chain with `chain.invoke()` and provide values for every placeholder.
- Compare direct model invocation (`llm.invoke()`) with invoking the complete chain (`chain.invoke()`).

**Expected Learning:**
- `invoke()` executes a model or a chain.
- A prompt template fills reusable blanks with supplied values.
- The `|` operator passes the output of one component to the next.
- `StrOutputParser` extracts the response as plain text.
- Every placeholder must have a matching input key.

### 7. Conversation History & Assistant Testing

**Concept:** Maintaining conversation context and checking whether assistant responses meet expected requirements.

**Implementation:**
- Build the Sweet Crumbs assistant using a prompt template, `MessagesPlaceholder`, a chain, and a history list.
- Add each user question and AI answer to the history.
- Create a `tests.csv` file containing real customer questions and a `must_include` phrase for each.
- Run the questions through the assistant and print PASS or FAIL.
- Calculate the overall pass rate and rerun tests after prompt changes.

**Expected Learning:**
- Conversation history must be supplied to the model/chain to maintain continuity.
- A test set helps detect regressions when prompts or code change.
- AI application testing can use example questions and expected answer requirements (evaluations/evals).

## Technology Stack

- **Programming Language:** Python
- **Development Environment:** Google Colab
- **LLM Framework:** LangChain
- **LLM Integration:** `langchain-groq` / `ChatGroq`
- **LLM Provider:** Groq API
- **Model:** `openai/gpt-oss-20b` (as used in the Day 3 tutorial)
- **Prompting:** `ChatPromptTemplate`, `MessagesPlaceholder`
- **Output Parsing:** `StrOutputParser`
- **Testing:** Python `csv` module and `tests.csv`
- **API Security:** `GROQ_API_KEY` stored in Colab Secrets and exposed through the environment

## Learning Outcomes

By completing Day 3, we will understand:

1. The difference between a chatbot and an AI agent.
2. The four basic components of an agent.
3. How the ReAct agent loop works.
4. When to use normal code, one LLM call, or an agent.
5. Why LangChain is used in LLM applications.
6. How to create model calls, prompt templates, and chains.
7. How to maintain conversation history and test assistant responses.

## Final Outcome

A LangChain-based **Sweet Crumbs Home Bakery** assistant that uses a reusable prompt template, maintains conversation history, returns plain-text responses through a chain, and can be evaluated using a `tests.csv` test set.
