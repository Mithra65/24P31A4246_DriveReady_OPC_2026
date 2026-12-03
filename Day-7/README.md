# Day 7: VS Code Project Setup, Agent Hand-Offs & Human-in-the-Loop Approval

**Drive Ready – AI Agents | One Person Company (OPC) Initiative**  
**Department of Technical Training, Aditya University**

## Overview

Day 7 moves the Sweet Crumbs Home Bakery project from a notebook-based setup into a structured Python project in VS Code. It introduces virtual environments, project files, environment variables, and Git exclusions for protecting secrets.

The implementation then splits the work into two focused roles: Sales & Support and Operations. A shared LangGraph state carries the order from one role to the next. A human approval step is added between preparing an order and saving it, using checkpoints, `interrupt()`, and `Command(resume=...)`. The objective is to build a controlled workflow in which the agent can prepare work but cannot save an order until the owner approves it.

## Tasks & Implementations

### 1. Moving from Google Colab to VS Code

**Concept:** Organizing the AI application as a maintainable local Python project.

**Implementation:**
- Create a project folder named `my-ai-workforce`.
- Open the folder in VS Code.
- Create separate files such as `app.py`, `graph.py`, and `tools.py`.
- Add `requirements.txt`, `.env`, and `.gitignore`.
- Run the application from the VS Code terminal.

**Expected Learning:**
- VS Code provides a structured environment for developing a multi-file Python application.
- Separating application logic into files makes the project easier to maintain.
- `app.py` acts as the entry point for running the application.

### 2. Virtual Environment, Dependencies & Secrets

**Concept:** Isolating project libraries and protecting sensitive credentials.

**Implementation:**
- Create a virtual environment using `python -m venv .venv`.
- Activate the environment in the terminal.
- Install the required libraries using `pip install -r requirements.txt`.
- Store `GROQ_API_KEY` in `.env`.
- Load environment variables using `load_dotenv()`.
- Add `.env`, `.venv/`, credentials, and generated data folders to `.gitignore`.

**Expected Learning:**
- A virtual environment keeps project dependencies separate.
- `requirements.txt` records the libraries needed by the project.
- `.env` stores secrets outside the source code.
- `.gitignore` prevents selected files, including secrets, from being committed to Git.

### 3. Splitting One Agent into Two Roles

**Concept:** Separating customer interaction from business operations.

**Implementation:**
- Define a Sales & Support role that talks to customers, answers questions, and prepares order details.
- Define an Operations role that processes an approved order and saves it.
- Decide which tasks belong to each role.
- Keep the roles focused rather than giving both agents overlapping responsibilities.

**Expected Learning:**
- Focused agents have clearer responsibilities.
- Sales & Support prepares the order.
- Operations handles the approved order and its record.
- Separating responsibilities makes the system easier to test and control.

### 4. Hand-Off Through Shared State

**Concept:** Passing structured information from one agent/node to another.

**Implementation:**
- Define a shared `BakeryState` using `TypedDict`.
- Include fields such as `message`, `order`, `approved`, and `reply`.
- Let Sales & Support write the prepared order into the state.
- Let the owner-approval step read the order.
- Let Operations read the approved order and save it.
- Use the Pydantic order structure introduced on Day 4.

**Expected Learning:**
- Shared state is the common record passed through the graph.
- A hand-off occurs when one step writes information that the next step reads.
- A fixed, validated order structure prevents the next step from guessing the data format.

### 5. Checkpoints – Save, Pause & Resume

**Concept:** Saving graph state so a workflow can continue after a pause.

**Implementation:**
- Compile the graph with a checkpointer such as `InMemorySaver`.
- Assign a `thread_id` through the graph configuration.
- Run the graph using the same thread ID for the same workflow.
- Understand how the saved state allows the graph to resume from a paused point.

**Expected Learning:**
- A checkpointer saves state after graph steps.
- The thread ID identifies the saved workflow run.
- The same thread ID is required to continue the paused run.
- In-memory checkpointing is suitable for the class exercise; durable storage is needed for production use.

### 6. Human-in-the-Loop (HITL) Approval

**Concept:** Keeping a human decision between AI preparation and important business actions.

**Implementation:**
- Identify actions that require the owner's approval, such as confirming an order or applying a discount.
- Prepare a short approval request containing the customer's name, item, quantity, date, and total.
- Provide clear yes/no choices.
- Ensure that Operations cannot save the order before approval.

**Expected Learning:**
- Human-in-the-Loop means a person participates in an AI workflow.
- AI can prepare information, while a human makes the final decision for important actions.
- Approval requests should contain enough information for a clear decision.
- Safety rules should be enforced by the workflow structure, not only by prompt instructions.

### 7. `interrupt()` & `Command(resume=...)`

**Concept:** Pausing a LangGraph workflow, collecting a human decision, and continuing the same run.

**Implementation:**
- Create an `owner_approval` node.
- Call `interrupt()` with the approval question and order details.
- Detect the `__interrupt__` result in the application.
- Collect the owner's yes/no response.
- Resume the graph using `Command(resume=answer)` and the same configuration/thread ID.
- Route approved orders to Operations and rejected orders to a decline response.

**Expected Learning:**
- `interrupt()` pauses the graph and returns control to the application.
- `Command(resume=...)` supplies the human's decision.
- The same thread ID identifies the paused workflow.
- Code before `interrupt()` may run again on resume, so saving should happen in a separate node after approval.

### 8. Building the Approval Graph – Sales → Owner → Operations

**Concept:** Enforcing approval as a required step before an order is saved.

**Implementation:**
- Create the Sales, owner-approval, Operations, and decline nodes.
- Connect Sales to owner approval.
- Add conditional routing based on the approval result.
- Route approved orders to Operations.
- Route rejected orders to a polite decline node.
- Save approved orders to `data/orders.csv`.
- Test both approval and rejection paths.

**Expected Learning:**
- The graph structure can enforce that no order is saved without approval.
- The approved path saves the order.
- The rejected path responds politely and leaves the order file unchanged.
- A Pydantic validation failure should stop an invalid order before approval.

## Technology Stack

- **Programming Language:** Python
- **Development Environment:** VS Code
- **LLM Framework:** LangChain
- **LLM Integration:** `ChatGroq`
- **LLM Provider:** Groq API
- **Workflow Framework:** LangGraph
- **Graph State:** `TypedDict`
- **Checkpointing:** `InMemorySaver`
- **Human Approval:** `interrupt()` and `Command(resume=...)`
- **Data Validation:** Pydantic
- **Configuration:** `python-dotenv` and `.env`
- **Project Environment:** Python `venv`
- **Local Order Storage:** CSV (`data/orders.csv`)
- **Version Control:** Git and `.gitignore`

## Learning Outcomes

By completing Day 7, we will understand:

1. How to move a notebook project into a structured VS Code project.
2. How to create and use a Python virtual environment.
3. How to manage dependencies and protect API keys.
4. How to divide an application into Sales & Support and Operations roles.
5. How shared state transfers structured information between nodes.
6. How checkpoints and thread IDs support pause-and-resume workflows.
7. How Human-in-the-Loop approval works.
8. How `interrupt()` and `Command(resume=...)` control workflow execution.
9. How to enforce an approval-before-save rule using LangGraph.

## Final Outcome

A VS Code-based **Sweet Crumbs Home Bakery** approval workflow in which Sales & Support prepares a validated order, the graph pauses for the owner's decision, and Operations saves the order to a CSV file only after approval.
