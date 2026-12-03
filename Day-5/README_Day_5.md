# Day 5: Agent Memory, Embeddings, Vector Databases & RAG

**Drive Ready – AI Agents | One Person Company (OPC) Initiative**  
**Department of Technical Training, Aditya University**

## Overview

Day 5 focuses on giving the Sweet Crumbs Home Bakery agent different forms of memory and the ability to look up business knowledge. It distinguishes conversation memory, customer memory, and knowledge memory, and introduces checkpointers and `thread_id` for keeping separate conversation histories.

The day also explains embeddings, vector databases, ChromaDB, document chunking, and Retrieval-Augmented Generation (RAG). The implementation stores bakery FAQs and policies in ChromaDB and creates a `search_faq` tool so the agent can retrieve relevant information before answering. The objective is to avoid placing large amounts of business information in every prompt and instead retrieve only the facts needed for each question.

## Tasks & Implementations

### 1. Three Kinds of Memory

**Concept:** Understanding the different information an agent may need to remember.

**Implementation:**
- Identify conversation memory: messages exchanged in the current chat.
- Identify customer memory: customer-specific facts that should be available across chats.
- Identify knowledge memory: business facts, FAQs, and policy documents.
- Match each memory type with an appropriate storage approach.

**Expected Learning:**
- Conversation memory stores the ongoing chat.
- Customer memory stores information about a particular customer across conversations.
- Knowledge memory stores business information that can be searched.
- Different memory types require different storage and retrieval methods.

### 2. Conversation Memory with Checkpointers & `thread_id`

**Concept:** Maintaining separate conversation histories for different customers.

**Implementation:**
- Create an agent with `checkpointer=InMemorySaver()`.
- Assign a unique `thread_id` to each customer's conversation.
- Pass the same thread ID in the configuration for every message in that conversation.
- Send messages from multiple customers using different thread IDs.
- Observe that each thread maintains its own history.

**Expected Learning:**
- A checkpointer saves conversation state.
- The same `thread_id` continues the same conversation.
- Different customers should use different thread IDs to avoid mixing histories.
- `InMemorySaver` stores state in memory and loses it when the runtime restarts; persistent storage is needed for durable memory.

### 3. Why Not Put Everything in the Prompt?

**Concept:** Understanding the cost and performance problems of sending large knowledge documents with every request.

**Implementation:**
- Compare a short system prompt containing a few business facts with a prompt containing a large policy document.
- Observe that all prompt content is sent repeatedly with each model call.
- Identify the need to search for only the information relevant to the customer's question.

**Expected Learning:**
- Small amounts of information can be included directly in a prompt.
- Large knowledge collections increase token usage and response time.
- Retrieving a few relevant facts is more efficient than sending every document on every request.

### 4. Embeddings – Meaning as Numbers

**Concept:** Understanding how text can be represented numerically so that similar meanings can be found.

**Implementation:**
- Convert text into embedding vectors using an embedding model.
- Compare semantically similar questions such as "Do you deliver?" and "Can you send the cake to my house?"
- Understand how similarity is used to identify related pieces of text.

**Expected Learning:**
- An embedding is a list of numbers representing the meaning of a piece of text.
- Texts with similar meanings tend to have nearby vector representations.
- Embeddings can find semantic relationships even when the exact words are different.
- Embeddings are different from tokens: tokens are text units, while embeddings are numerical representations.

### 5. Vector Database – ChromaDB

**Concept:** Storing text and searching for semantically similar information.

**Implementation:**
- Install and import `chromadb`.
- Create a ChromaDB client.
- Create or retrieve a collection named `sweet_crumbs_faq`.
- Add FAQ IDs and corresponding document text.
- Search the collection using `query_texts` and `n_results`.
- Inspect the returned documents.

**Expected Learning:**
- A vector database stores text with its embedding representation.
- ChromaDB can create embeddings for the stored documents and retrieve similar content.
- `.add()` stores records and `.query()` searches for relevant records.
- ChromaDB retrieves information; the LLM generates the natural-language answer.

### 6. Chunking – Splitting Documents

**Concept:** Dividing large documents into smaller, meaningful pieces before indexing them.

**Implementation:**
- Split long text into smaller chunks.
- Use a chunk size and overlap.
- Keep each chunk focused on one topic or idea.
- For the bakery FAQ, use one FAQ as one natural chunk.
- Understand how text-splitting libraries can help with larger documents.

**Expected Learning:**
- Chunking makes retrieval more focused.
- Very large chunks may contain unrelated information.
- Very small chunks may lose context.
- A small overlap helps preserve information near chunk boundaries.

### 7. RAG – Retrieve, Then Answer

**Concept:** Using retrieved business knowledge to ground an LLM response.

**Implementation:**
- Store bakery FAQs and policies in ChromaDB.
- Create a `search_faq` tool that searches the vector collection.
- Give the tool to the agent.
- Ask questions using different wording from the stored FAQ.
- Retrieve the most relevant documents and use them to prepare the answer.

**Expected Learning:**
- RAG stands for Retrieval-Augmented Generation.
- The retrieval step finds relevant information from the knowledge store.
- The generation step uses the retrieved information to answer the question.
- RAG helps ground answers in business documents without putting the entire document collection in the prompt.

### 8. Single-Agent Sign-Off & Complete Build

**Concept:** Combining tools, conversation memory, and knowledge retrieval in one assistant.

**Implementation:**
- Load the bakery's knowledge and FAQ information.
- Create the `search_faq` tool.
- Combine it with the existing tools such as `get_price`, `is_open`, and `log_order`.
- Create the agent with a checkpointer.
- Use a thread ID for each conversation.
- Add new customer questions to the existing test set and run the tests.

**Expected Learning:**
- Combine memory, tools, and RAG in one agent.
- Keep customer conversations separate.
- Retrieve relevant business knowledge when needed.
- Test the complete single-agent assistant before moving to multi-agent workflows.

## Technology Stack

- **Programming Language:** Python
- **Development Environment:** Google Colab
- **LLM Framework:** LangChain
- **Agent Framework:** LangChain agent with checkpointer
- **LLM Integration:** `ChatGroq`
- **LLM Provider:** Groq API
- **Conversation Checkpointing:** `InMemorySaver`
- **Vector Database:** ChromaDB (`chromadb`)
- **Knowledge Retrieval:** Embeddings and similarity search
- **RAG Tool:** `search_faq`
- **Testing:** Existing `tests.csv` test set

## Learning Outcomes

By completing Day 5, we will understand:

1. The difference between conversation, customer, and knowledge memory.
2. How checkpointers and thread IDs maintain separate conversations.
3. Why large knowledge collections should not always be placed in prompts.
4. How embeddings represent the meaning of text.
5. How ChromaDB stores and retrieves semantically similar information.
6. Why documents are split into chunks before retrieval.
7. How RAG retrieves relevant information before generating an answer.
8. How to combine tools, memory, and RAG in a single agent.

## Final Outcome

A complete **Sweet Crumbs Home Bakery** single-agent assistant that maintains separate conversation histories, looks up relevant FAQs and policies from ChromaDB using RAG, and uses its business tools to answer questions and handle orders.
