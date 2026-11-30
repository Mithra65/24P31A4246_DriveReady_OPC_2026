# Day 2: Prompt Engineering Experiments, Structured Outputs & Chatbot Development

**Drive Ready – AI Agents | One Person Company (OPC) Initiative**  
**Department of Technical Training, Aditya University**

## Overview

Day 2 focuses on practical experimentation with Large Language Models (LLMs), exploring how system prompt rules, few-shot examples, structured JSON outputs, and conversational memory influence AI chatbot behaviour.

The implementations begin with the sample business assistant for **Sweet Crumbs Home Bakery**, extending the concepts taught during the class through five practical experiments. These experiments demonstrate how to control chatbot responses, classify customer messages, extract structured order information, and manage conversation history.

The final implementation applies these concepts to a real-world business use case: **Mithra Vastras**, an ethnic clothing business specializing in sarees and traditional wear.

The objective is to understand how to experiment with prompt engineering techniques, process structured information using Python, manage chatbot memory, and develop a customized AI assistant for a business-specific application.

## Tasks & Implementations

### 1. Prompt Parts – With RULES vs Without RULES

**Concept:** Understanding how system prompt instructions and behavioural rules influence LLM responses.

**Implementation:**
- Create two different system prompts for Sweet Crumbs Home Bakery.
- Remove the RULES section from the first prompt.
- Ask the chatbot: "Can you deliver in 1 hour?"
- Restore the RULES section in the second prompt.
- Ask the same question and compare both responses.

**Expected Learning:**
- Understand the importance of system prompt structure.
- Observe how explicit rules influence chatbot behaviour.
- Learn how system instructions help prevent unsupported promises and incorrect responses.

### 2. Few-Shot Classification

**Concept:** Teaching an LLM to classify customer messages using predefined examples.

**Implementation:**
- Create a customer message classifier for Sweet Crumbs Home Bakery.
- Define three example messages with their corresponding categories.
- Use three categories: ORDER, ENQUIRY, and OTHER.
- Include the examples in the system prompt using few-shot prompting.
- Test the classifier using five new customer messages.
- Observe how the chatbot identifies and assigns categories to different inputs.

**Expected Learning:**
- Understand few-shot prompting and example-based learning.
- Learn how to classify customer messages using LLMs.
- Observe how providing examples helps guide model responses.
- Explore the use of AI-based classification in customer enquiry management.

### 3. Structured JSON Output & Parsing

**Concept:** Generating structured information from natural language inputs and processing it using Python.

**Implementation:**
- Create a system prompt instructing the chatbot to extract customer order details.
- Ask the chatbot to return the order information in JSON format.
- Extract the following fields:
  - Name
  - Item
  - Quantity
  - Date
  - Eggless
- Generate the JSON response using the LLM.
- Convert the generated JSON string into a Python dictionary using `json.loads()`.
- Implement `try/except` to handle invalid JSON responses.
- Access and display individual order details.

**Expected Learning:**
- Understand structured output generation using LLMs.
- Learn the difference between JSON strings and Python dictionaries.
- Use `json.dumps()` and `json.loads()` for data conversion.
- Handle JSON parsing errors using exception handling.
- Understand how structured AI responses can be used in business applications.

### 4. Conversational Memory & MAX_TURNS Experiment

**Concept:** Understanding how limiting conversation history affects an LLM's ability to remember previous interactions.

**Implementation:**
- Set `MAX_TURNS = 2` in the chatbot implementation.
- Tell the chatbot: "My name is Mithra."
- Continue the conversation for three turns with different messages.
- Ask the chatbot to recall the previously provided name.
- Observe whether the chatbot remembers the information.
- Analyse how limiting the conversation history affects the response.

**Expected Learning:**
- Understand how conversation history is maintained in chatbot applications.
- Explore the role of `MAX_TURNS` in controlling the context provided to an LLM.
- Observe how older messages can be removed from the conversation context.
- Understand the relationship between memory limits and conversational continuity.

### 5. Domain Adaptation for OPC – Mithra Vastras

**Concept:** Transforming the existing bakery chatbot into a business-specific AI assistant for an ethnic clothing business.

**Business:** Mithra Vastras – Ethnic Clothing & Traditional Wear

**Implementation:**

Adapt the existing Sweet Crumbs Home Bakery chatbot to serve as a virtual customer assistant for Mithra Vastras.

**Business Knowledge:**
- Business Name: Mithra Vastras
- Business Category: Ethnic Clothing and Traditional Wear
- Main Products: Sarees, kurtis and traditional ethnic wear.
- Product Catalogue: Product names and prices stored using a Python dictionary.
- Price Calculation: A custom Python function to calculate the total price based on product quantity.
- Customer Interaction: Answer product enquiries and provide pricing information.

**System Instructions:**
- Act as a polite and helpful virtual assistant for Mithra Vastras.
- Provide product details using the available catalogue.
- Never invent product prices or unavailable product information.
- Do not promise product availability without confirmation.
- If information is unavailable, politely ask customers to contact Mithra Vastras for confirmation.
- Keep responses simple, friendly, and customer-oriented.

**Test Cases:**
1. "What is the price of Bember Crush Saree?"
2. "What is the price of Kalamkari Saree?"
3. "Do you have cotton kurtis?"
4. "I want to buy two Roman Silk Kurtis."
5. "What is the price of a Silk Saree?"

**Expected Learning:**
- Understand domain adaptation using system prompts.
- Learn how Python dictionaries can be used to maintain a business product catalogue.
- Implement custom Python functions with docstrings.
- Transform a general-purpose LLM into a business-specific chatbot.
- Apply prompt engineering and LLM integration to a real-world One Person Company (OPC) use case.

## Technology Stack

- **Programming Language:** Python
- **Development Environment:** Google Colab
- **LLM Integration:** OpenAI Python SDK
- **LLM Provider:** Groq API
- **Model:** OpenAI GPT-OSS 120B (through Groq API)
- **Prompt Engineering:** System prompts and few-shot examples
- **Structured Data:** Python Dictionaries and JSON
- **Error Handling:** Python Try/Except
- **API Security:** Google Colab Secrets for securely storing API keys

## Learning Outcomes

By completing Day 2, we will understand:

1. How system prompt rules influence LLM behaviour.
2. How few-shot prompting enables example-based classification.
3. How to generate and process structured JSON outputs.
4. How conversation history and memory limits affect chatbot responses.
5. How to develop a business-specific AI chatbot using Python, custom functions, and system prompts.

## Final Outcome

A collection of practical LLM experiments demonstrating prompt engineering, few-shot classification, structured JSON generation, and conversational memory management, progressing from the original Sweet Crumbs Home Bakery assistant to a customized virtual customer assistant for **Mithra Vastras**.
