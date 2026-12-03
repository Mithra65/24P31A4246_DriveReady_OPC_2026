# Day 4: Agent Tools, Function Calling, Structured Output & Google Sheets

**Drive Ready – AI Agents | One Person Company (OPC) Initiative**  
**Department of Technical Training, Aditya University**

## Overview

Day 4 extends the Sweet Crumbs Home Bakery assistant from answering questions to performing useful actions. It introduces tools and function calling, where the LLM decides which tool is needed and the Python application executes the corresponding function.

The day also covers writing clear tools with `@tool`, creating an agent with `create_agent`, handling rate limits and tool errors, validating order information with Pydantic, and saving orders to Google Sheets. The objective is to turn customer messages into structured, validated order records and connect the agent to an external business data store.

## Tasks & Implementations

### 1. Why Agents Need Tools

**Concept:** Understanding why an LLM needs tools to access live information and perform actions.

**Implementation:**
- Identify tasks the bakery assistant cannot reliably complete from its prompt alone.
- Create Python functions for looking up menu prices and checking opening hours.
- Create a function to save an order.
- Provide these functions to the agent as tools.

**Expected Learning:**
- An LLM's built-in knowledge is not a substitute for current business data.
- Tools allow an agent to look up information and perform actions.
- Python functions act as the agent's hands.

### 2. Function Calling – How It Works

**Concept:** Understanding how the model requests a tool and how the application executes it.

**Implementation:**
- Give the agent a list of available tools and their descriptions.
- Send a customer request to the model.
- Observe the model's tool-call request.
- Let the application execute the selected Python function.
- Return the function result to the model so it can prepare the final response.

**Expected Learning:**
- The model chooses or requests a tool; it does not directly execute Python code.
- The application runs the function and sends the result back to the model.
- Tool results help the agent answer using current information.

### 3. Writing Good Tools with `@tool`

**Concept:** Creating tools that the model can understand and select correctly.

**Implementation:**
- Use the `@tool` decorator to expose Python functions as tools.
- Give each tool a clear name and a useful docstring.
- Add type hints and sensible default values.
- Implement tools such as `get_price`, `is_open`, and `log_order`.
- Test each function independently before giving it to the agent.

**Expected Learning:**
- Tool names and descriptions help the model understand when to use a tool.
- Type hints describe the expected input and output.
- Docstrings explain the purpose of the function.
- Tools should perform one clear job and return useful results.

### 4. Creating an Agent with Tools

**Concept:** Connecting an LLM, system instructions, and Python tools into one agent.

**Implementation:**
- Configure the chat model using `ChatGroq`.
- Define the bakery's menu and business information.
- Create the required tools.
- Create the agent using `create_agent(model=..., tools=..., system_prompt=...)`.
- Send customer questions and order requests to the agent.
- Inspect the execution trace to understand which tools were called.

**Expected Learning:**
- `create_agent` combines the model, instructions, and tools.
- The agent can choose tools based on the customer's request.
- A trace helps inspect the agent's decisions and tool execution.

### 5. Rate Limits & Tool Errors

**Concept:** Understanding API failures and handling tool errors safely.

**Implementation:**
- Observe API rate-limit responses such as HTTP 429.
- Identify authentication failures such as HTTP 401.
- Configure retries where appropriate.
- Handle tool failures and provide a polite response instead of exposing raw errors.
- Avoid repeatedly calling a failing service without a sensible retry strategy.

**Expected Learning:**
- Rate limits restrict how frequently an API can be called.
- Authentication errors can indicate an invalid or missing credential.
- Error handling makes the assistant more reliable.
- The customer should receive a clear message when an action cannot be completed.

### 6. Structured Output with Pydantic

**Concept:** Converting free-form customer messages into validated, structured order data.

**Implementation:**
- Define an order model using Pydantic `BaseModel`.
- Add fields such as customer name, item, quantity, date, and eggless preference.
- Define field types and allowed values.
- Validate extracted order information before saving it.
- Test missing fields, incorrect types, and values outside the allowed list.

**Expected Learning:**
- Pydantic defines the expected structure and types of data.
- Validation catches missing or invalid information before the application uses it.
- `Literal` can restrict a field to a fixed set of allowed values.
- Structured output makes downstream operations more reliable.

### 7. Saving Orders to Google Sheets

**Concept:** Connecting the agent to a spreadsheet for persistent business order records.

**Implementation:**
- Authenticate with Google in Colab.
- Use `gspread` and Google authentication credentials.
- Create or open the **Sweet Crumbs Orders** spreadsheet.
- Access the first worksheet using `sheet1`.
- Add column headings and append validated order rows using `append_row()`.

**Expected Learning:**
- Google Sheets can act as a simple order-record store for a small business.
- `gspread` provides Python methods to work with spreadsheets.
- Each order can be stored as a row.
- The owner can view updated order records in Google Sheets.

### 8. Putting It Together – The `log_order` Tool

**Concept:** Connecting customer conversation, tool execution, validation, and order storage.

**Implementation:**
- Receive an order request from the customer.
- Extract the required order fields.
- Validate the order using Pydantic.
- Calculate or retrieve the required price using the relevant tool.
- Use `log_order` to append the order to Google Sheets.
- Return a customer-friendly confirmation or an error message.

**Expected Learning:**
- Understand the complete flow from a customer message to a saved order.
- Validate data before performing an external action.
- Separate information lookup, validation, and saving into clear functions.

## Technology Stack

- **Programming Language:** Python
- **Development Environment:** Google Colab
- **LLM Framework:** LangChain
- **LLM Integration:** `langchain-groq` / `ChatGroq`
- **LLM Provider:** Groq API
- **Agent Creation:** `create_agent`
- **Tool Integration:** `@tool` and Python functions
- **Data Validation:** Pydantic (`BaseModel`, field types, `Literal`)
- **Spreadsheet Integration:** `gspread`
- **Google Authentication:** Google Colab authentication and Google credentials
- **Data Storage:** Google Sheets
- **Error Handling:** Python exceptions and API retry handling

## Learning Outcomes

By completing Day 4, we will understand:

1. Why AI agents need tools to access live data and perform actions.
2. How function calling connects an LLM to Python functions.
3. How to create clear and reusable tools using `@tool`.
4. How to build an agent using `create_agent`.
5. How to identify and handle API rate limits and tool errors.
6. How Pydantic validates structured order data.
7. How to connect Python applications to Google Sheets.
8. How to build an order-saving workflow using tools.

## Final Outcome

A **Sweet Crumbs Home Bakery** agent that can look up menu information, validate customer order details using Pydantic, and save valid orders to a Google Sheet through a `log_order` tool.
