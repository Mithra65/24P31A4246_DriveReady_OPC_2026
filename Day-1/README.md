# Day 1: LLM Foundations, Prompt Engineering & API Mechanics

**Drive Ready – AI Agents | One Person Company (OPC) Initiative**  
**Department of Technical Training, Aditya University**

## Overview

Day 1 introduces the fundamental concepts of Large Language Models (LLMs), focusing on how model parameters, system instructions, tokenization, and conversational memory influence AI chatbot behaviour.

The implementations begin with a sample business assistant for **Sweet Crumbs Home Bakery** to understand the core concepts of LLM integration and prompt engineering. The final implementation applies these concepts to a real-world business use case: **Mithra Vastras**, an ethnic clothing business specializing in sarees and traditional wear.

The objective is to understand how to build a business-oriented AI assistant that provides accurate product information, responds to customer enquiries, follows business rules, and avoids generating unsupported information.

## Tasks & Implementations

### 1. Temperature Tuning & Output Determinism

**Concept:** Understanding how temperature affects the creativity and consistency of LLM responses.

**Implementation:**
- Connect to an LLM using an API.
- Configure the model with `temperature=0.2` and `temperature=1.2`.
- Ask the same question, such as suggesting a tagline for Sweet Crumbs Home Bakery, three times with each setting.
- Compare the generated responses.

**Expected Learning:**
- Low temperature produces more focused and consistent responses.
- High temperature produces more creative and varied responses.
- Understand the relationship between temperature and output randomness.

### 2. Grounding & Hallucination Mitigation

**Concept:** Preventing AI from generating incorrect or unsupported information.

**Implementation:**
- Define a system prompt containing the bakery's business information and rules.
- Add strict instructions such as: "Never promise delivery times; if you do not know, say so."
- Test the chatbot with questions such as "Do you deliver to Kakinada?"
- Observe how the chatbot handles information that is not included in its knowledge.

**Expected Learning:**
- Understand hallucinations in LLMs.
- Use system prompts to control chatbot behaviour.
- Ensure that the chatbot admits uncertainty instead of inventing information.

### 3. Statelessness vs Conversational Memory

**Concept:** Understanding how LLM APIs handle conversation history.

**Implementation:**
- Make an initial API call with the message: "My name is Ravi."
- Make a separate API call asking: "What is my name?"
- Observe whether the model remembers the previous message.
- Make another API call by including the previous conversation history.

**Expected Learning:**
- Understand that API calls are generally stateless unless conversation history is maintained or supplied.
- Learn how message history enables conversational continuity.
- Understand the role of system, user, and assistant messages.

### 4. Token Usage & Multilingual Efficiency Analysis

**Concept:** Understanding how different languages affect token consumption.

**Implementation:**
- Send an English prompt: "Can I get an eggless cake today evening?"
- Send its Telugu equivalent: "ఈ రోజు సాయంత్రం నాకు ఎగ్‌లెస్ కేక్ దొరుకుతుందా?"
- Retrieve and compare the prompt token usage for both requests.
- Analyse the difference in token consumption.

**Expected Learning:**
- Understand how text is converted into tokens.
- Compare token usage across languages.
- Observe how multilingual text can have different tokenization costs depending on the model and tokenizer.

### 5. Domain Adaptation for OPC – Mithra Vastras

**Concept:** Transforming a general-purpose chatbot into a business-specific AI assistant.

**Business:** Mithra Vastras – Ethnic Clothing & Traditional Wear

**Implementation:**

Adapt the existing LLM chatbot to serve as a virtual customer assistant for Mithra Vastras.

**Business Knowledge:**
- Business Name: Mithra Vastras
- Business Category: Ethnic Clothing and Traditional Wear
- Main Products: Sarees, kurtis, panche and dhotis.
- Product Information: Product names, prices, available sizes, designs, and other details provided by the business.
- Customer Interaction: Answer product enquiries, provide pricing information, and guide customers through ordering.
- Order Channel: WhatsApp and Instagram direct messages.

**System Instructions:**
- Act as a polite and helpful virtual assistant for Mithra Vastras.
- Provide product details only from the available business information.
- Never invent prices, stock availability, fabric details, or delivery promises.
- If a product detail is unavailable, politely inform the customer.
- Guide interested customers to contact Mithra Vastras through its official ordering channel.
- Keep responses simple, friendly, and customer-oriented.

**Test Cases:**
1. "What products are available at Mithra Vastras?"
2. "What is the price of this saree?"
3. "Do you have kurtis available?"
4. "How can I place an order?"
5. "Can you tell me the price of a product that is not in your information?"

**Expected Learning:**
- Understand domain adaptation using system prompts.
- Convert a general LLM into a business-specific chatbot.
- Provide grounded and reliable customer support.
- Apply prompt engineering to a real-world One Person Company (OPC) use case.

## Technology Stack

- **Programming Language:** Python
- **Development Environment:** Google Colab
- **LLM Integration:** LangChain
- **LLM Provider:** Groq API
- **Model:** Configured Groq-supported chat model
- **Prompt Engineering:** System and user messages
- **API Security:** Google Colab Secrets for securely storing API keys

## Learning Outcomes

By completing Day 1, we will understand:

1. How temperature influences LLM responses.
2. How system prompts help prevent hallucinations.
3. How stateless API calls and conversational history work.
4. How tokenization affects multilingual prompts.
5. How to adapt an LLM chatbot for a real-world business.

## Final Outcome

A business-oriented AI chatbot that demonstrates the fundamental concepts of LLMs and prompt engineering, beginning with a sample bakery assistant and progressing to a customized virtual customer assistant for **Mithra Vastras**.
