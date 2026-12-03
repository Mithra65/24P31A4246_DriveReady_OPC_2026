# Day 6: AI Workflows, Planning Techniques & LangGraph

**Drive Ready – AI Agents | One Person Company (OPC) Initiative**  
**Department of Technical Training, Aditya University**

## Overview

Day 6 introduces workflows and planning techniques and explains when to use a predefined workflow instead of giving an agent full freedom to decide every step. It begins with a simple Python router and then rebuilds the routing logic using LangGraph.

The implementation introduces graph state, nodes, edges, conditional edges, graph compilation, visualization, and streaming. The Sweet Crumbs Home Bakery assistant is organized into a workflow that classifies a customer message and routes it to the appropriate focused agent. The objective is to understand how LangGraph makes multi-step AI workflows easier to structure, control, inspect, and test.

## Tasks & Implementations

### 1. Workflows vs Agents

**Concept:** Understanding the difference between predefined steps and an agent that decides its own steps.

**Implementation:**
- Identify tasks where the steps are already known.
- Design a fixed workflow for those tasks.
- Identify tasks where an agent needs to choose the next action.
- Combine workflows and agents where a controlled process still needs AI decision-making.

**Expected Learning:**
- A workflow follows a predefined path.
- An agent can decide which action to take next.
- Workflows are easier to control when the process is known.
- Agents are useful when the next step cannot be fully specified in advance.

### 2. Planning Techniques

**Concept:** Understanding approaches an agent can use to work through a task.

**Implementation:**
- Study the planning approaches covered in the Day 6 tutorial, including ReAct and Plan-and-Execute.
- Understand how an agent can reason about a task, select an action, observe its result, and continue.
- Compare planning approaches with a fixed sequence of workflow steps.

**Expected Learning:**
- Planning helps break a task into actions.
- ReAct combines reasoning and acting in a repeated loop.
- Plan-and-Execute separates creating a plan from carrying out the steps.
- The approach should match the task's complexity and control requirements.

### 3. Building a Router in Plain Python

**Concept:** Understanding message classification and routing before using a graph framework.

**Implementation:**
- Create a classifier that identifies the customer's intent.
- Use Python conditions to route messages to the relevant handler.
- Test different types of messages, such as an order request, FAQ, or other enquiry.
- Observe how the selected path changes based on the intent.

**Expected Learning:**
- A router decides which handler should process a message.
- Simple routing can be implemented using normal Python conditions.
- Starting with plain Python makes the workflow logic easier to understand before moving to LangGraph.

### 4. LangGraph State

**Concept:** Understanding the shared data that travels through the graph.

**Implementation:**
- Define the workflow state using `TypedDict`.
- Add fields such as the customer message, detected intent, and reply.
- Make each node read the state and return only the fields it updates.
- Pass the shared state through the workflow.

**Expected Learning:**
- State stores information shared between workflow steps.
- Nodes can read information written by earlier nodes.
- A node returns a dictionary containing the keys it updates.
- A clear state structure makes the workflow easier to maintain.

### 5. Nodes, Edges & Graph Compilation

**Concept:** Representing a workflow as connected steps.

**Implementation:**
- Create a `StateGraph` using the state definition.
- Add Python functions as nodes using `add_node()`.
- Connect nodes using `add_edge()`.
- Define the entry point with `START` and the ending with `END`.
- Compile the graph using `compile()`.
- Run the graph using `graph.invoke()`.

**Expected Learning:**
- A node represents a step or Python function.
- An edge represents the connection between steps.
- `START` marks where the graph begins.
- `END` marks where the graph finishes.
- `compile()` prepares the graph for execution.

### 6. Conditional Edges – Dynamic Routing

**Concept:** Choosing the next node based on the result of a previous step.

**Implementation:**
- Create a routing function that reads the workflow state.
- Return a route label based on the detected intent.
- Use `add_conditional_edges()` to connect each label to its destination node.
- Test all routing branches and ensure every returned label has a matching destination.

**Expected Learning:**
- Conditional edges allow a graph to follow different paths.
- A routing function decides which path should be taken.
- The route labels and destination mapping must remain consistent.
- Conditional routing is useful for separating different types of customer requests.

### 7. Visualizing & Streaming the Graph

**Concept:** Inspecting the graph structure and observing its execution step by step.

**Implementation:**
- Draw the graph using its Mermaid representation.
- Use `graph.stream()` with `stream_mode="updates"`.
- Print each node's update as the workflow runs.
- Compare the complete result from `graph.invoke()` with the step-by-step output from `graph.stream()`.

**Expected Learning:**
- Graph visualization helps verify the intended workflow structure.
- `invoke()` returns the completed result.
- `stream()` exposes updates as individual steps execute.
- Streaming helps identify which node ran and what it changed.

### 8. Agents Inside a Workflow – Sweet Crumbs Router

**Concept:** Combining workflow routing with focused agents.

**Implementation:**
- Create a classifier for incoming customer messages.
- Create focused handlers/agents for the relevant request types.
- Add the classifier and handlers as graph nodes.
- Connect them using normal and conditional edges.
- Compile and test the complete Sweet Crumbs routing graph.

**Expected Learning:**
- A workflow can control which focused agent handles a task.
- The workflow manages the overall path while the agent handles its assigned work.
- Combining workflows and agents provides both structure and flexibility.

## Technology Stack

- **Programming Language:** Python
- **Development Environment:** Google Colab
- **LLM Framework:** LangChain
- **LLM Integration:** `ChatGroq`
- **LLM Provider:** Groq API
- **Workflow Framework:** LangGraph
- **Graph Construction:** `StateGraph`, `START`, `END`
- **State Definition:** Python `TypedDict`
- **Routing:** Python routing functions and `add_conditional_edges()`
- **Execution:** `graph.invoke()` and `graph.stream()`
- **Visualization:** Mermaid graph representation

## Learning Outcomes

By completing Day 6, we will understand:

1. The difference between workflows and autonomous agents.
2. The planning approaches introduced in the session.
3. How to create a basic router using Python.
4. How LangGraph represents workflow state.
5. The roles of nodes, edges, `START`, and `END`.
6. How to build and compile a `StateGraph`.
7. How conditional edges route messages dynamically.
8. How to visualize and stream graph execution.
9. How focused agents can operate inside a controlled workflow.

## Final Outcome

A **Sweet Crumbs Home Bakery** routing workflow built using LangGraph, with shared state, a classifier, focused handlers/agents, conditional routing, graph visualization, and step-by-step execution monitoring.
