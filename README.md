# Enterprise Knowledge Assistant using CrewAI, RAGAS and MCP

## Project Overview

The Enterprise Knowledge Assistant is an AI-powered application that enables employees to retrieve accurate enterprise information from multiple knowledge sources using Retrieval Augmented Generation (RAG), CrewAI multi-agent orchestration, MCP integration, and RAGAS evaluation.

The solution addresses the challenge of information fragmentation across policy documents, support guides, coding standards, project management systems, and knowledge repositories.

The application demonstrates all mandatory concepts covered in the L3 Agentic AI training:

- CrewAI
- RAG
- RAGAS
- MCP Server Integration

---

# Business Problem

Organizations store information across multiple disconnected systems such as:

- Knowledge repositories
- Policy documents
- Project management systems
- Support documentation
- Internal process guides

Employees often spend significant time searching for relevant information.

This leads to:

- Reduced productivity
- Delayed decision making
- Knowledge silos
- Increased operational costs

The Enterprise Knowledge Assistant provides a centralized conversational interface that retrieves information from enterprise knowledge sources and external systems.

---

# Solution Objectives

The objectives of this project are:

- Provide a centralized enterprise knowledge assistant
- Demonstrate CrewAI multi-agent architecture
- Implement Retrieval Augmented Generation (RAG)
- Integrate an MCP Server
- Evaluate generated responses using RAGAS
- Deliver a user-friendly Streamlit interface

---

# Key Features

### CrewAI Multi-Agent System

- Research Agent
- Response Generation Agent
- Evaluation Agent

### RAG Pipeline

- Document Loading
- Chunking
- Embedding Generation
- Vector Database Storage
- Context Retrieval
- Response Generation

### MCP Integration

- SQLite MCP Server
- External project information retrieval

### RAGAS Evaluation

- Faithfulness
- Answer Relevancy
- Context Precision
- Context Recall

### User Interface

- Streamlit Web Application

---

# Solution Architecture

```text
                        +-------------------+
                        |     User Query    |
                        +---------+---------+
                                  |
                                  v
                      +-----------------------+
                      |     Streamlit UI      |
                      +-----------+-----------+
                                  |
                                  v
                      +-----------------------+
                      |      CrewAI Crew      |
                      +-----------+-----------+
                                  |
             +--------------------+--------------------+
             |                                         |
             v                                         v
 +-----------------------+                 +-----------------------+
 |    RAG Retrieval      |                 |      MCP Server       |
 |      ChromaDB         |                 |        SQLite         |
 +-----------+-----------+                 +-----------+-----------+
             |                                         |
             v                                         v
 +-----------------------+                 +-----------------------+
 |  Enterprise Knowledge |                 | Project Information   |
 |       Documents       |                 | Manager, Status       |
 +-----------------------+                 +-----------------------+
                                  |
                                  v
                      +-----------------------+
                      | Response Generation   |
                      +-----------+-----------+
                                  |
                                  v
                      +-----------------------+
                      |   RAGAS Evaluation    |
                      +-----------+-----------+
                                  |
                                  v
                      +-----------------------+
                      |    Final Response     |
                      +-----------------------+
```

---

# Technology Stack

| Component | Technology |
|------------|------------|
| Programming Language | Python 3.11 |
| Agent Framework | CrewAI |
| User Interface | Streamlit |
| LLM | Anthropic Claude |
| Embeddings | Sentence Transformers |
| Vector Database | ChromaDB |
| MCP Server | SQLite MCP |
| Evaluation Framework | RAGAS |
| Database | SQLite |
| Environment | Windows 10 |

---

# Project Structure

```text
Enterprise-Knowledge-Assistant
│
├── app.py
│
├── crew
│   ├── research_agent.py
│   ├── response_agent.py
│   ├── evaluation_agent.py
│   └── crew_runner.py
│
├── rag
│   ├── ingest.py
│   ├── retriever.py
│   ├── embeddings.py
│   └── chroma_db
│
├── evaluation
│   └── ragas_eval.py
│
├── mcp
│   ├── sqlite_mcp_server.py
│   └── sqlite_tool.py
│
├── knowledge_base
│   ├── leave_policy.txt
│   ├── travel_policy.txt
│   ├── coding_standards.txt
│   ├── escalation_matrix.txt
│   └── support_guide.txt
│
├── screenshots
│
├── requirements.txt
│
├── README.md
│
└── .env
```

---

# CrewAI Implementation

The project uses CrewAI to orchestrate multiple AI agents.

---

## Agent 1: Research Agent

### Role

Enterprise Research Specialist

### Goal

Retrieve relevant information from enterprise knowledge sources and external systems.

### Responsibilities

- Search ChromaDB
- Retrieve document chunks
- Query MCP Server
- Collect relevant context

---

## Agent 2: Response Generation Agent

### Role

Enterprise Knowledge Assistant

### Goal

Generate accurate and contextual answers.

### Responsibilities

- Analyze retrieved context
- Generate final response
- Ensure factual consistency
- Format user-friendly answers

---

## Agent 3: Evaluation Agent

### Role

Quality Assurance Specialist

### Goal

Evaluate generated responses.

### Responsibilities

- Validate answer quality
- Calculate RAGAS metrics
- Provide interpretation

---

# CrewAI Workflow

```text
User Question
      |
      v
Research Agent
      |
      v
Retrieve RAG Context
      |
      v
Retrieve MCP Data
      |
      v
Response Agent
      |
      v
Generate Final Answer
      |
      v
Evaluation Agent
      |
      v
Calculate RAGAS Metrics
      |
      v
Return Results
```

---

# RAG Implementation

The project implements a complete Retrieval Augmented Generation pipeline.

---

## Document Sources

The knowledge base consists of:

### leave_policy.txt

Contains:

- Annual Leave Policy
- Sick Leave Policy
- Emergency Leave Policy

### travel_policy.txt

Contains:

- Travel Approvals
- Flight Policy
- Hotel Reimbursement

### coding_standards.txt

Contains:

- Angular Standards
- Git Standards
- Security Standards
- Testing Standards

### escalation_matrix.txt

Contains:

- P1 Escalation Process
- P2 Escalation Process
- Escalation Hierarchy

### support_guide.txt

Contains:

- Password Reset
- VPN Troubleshooting
- Laptop Support
- Email Support

---

## Chunking Strategy

Chunk Size:

```text
500
```

Chunk Overlap:

```text
50
```

Purpose:

- Preserve context
- Improve retrieval quality
- Reduce information loss

---

## Embedding Model

```text
sentence-transformers/all-MiniLM-L6-v2
```

Advantages:

- Lightweight
- Fast
- High semantic similarity accuracy

---

## Vector Database

```text
ChromaDB
```

Responsibilities:

- Store embeddings
- Similarity search
- Retrieve relevant chunks

---

# MCP Integration

## MCP Server

SQLite MCP Server

---

## Database

```sql
projects
```

Example Data:

| Project | Manager | Status |
|-----------|-----------|-----------|
| Phoenix | John Smith | Active |
| Atlas | Sarah Johnson | Active |

---

## MCP Use Case

Question:

```text
Who manages Project Phoenix?
```

MCP Response:

```json
{
  "manager": "John Smith",
  "status": "Active"
}
```

---

# RAGAS Evaluation

The project evaluates generated responses using RAGAS.

---

## Faithfulness

Measures:

- Grounding of answer in retrieved context

Ideal Score:

```text
> 0.8
```

---

## Answer Relevancy

Measures:

- Relevance of answer to question

Ideal Score:

```text
> 0.8
```

---

## Context Precision

Measures:

- Relevance of retrieved documents

Ideal Score:

```text
> 0.8
```

---

## Context Recall

Measures:

- Completeness of retrieved information

Ideal Score:

```text
> 0.8
```

---

# Installation Guide

## Step 1: Clone Repository

```bash
git clone <repository-url>
cd Enterprise-Knowledge-Assistant
```

---

## Step 2: Create Virtual Environment

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

---

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Step 4: Configure Environment Variables

Create:

```text
.env
```

Add:

```env
ANTHROPIC_API_KEY=YOUR_API_KEY
```

---

# Execution Steps

## Build Vector Database

```bash
python rag\ingest.py
```

Expected Output:

```text
Stored 11 chunks
```

---

## Test Retrieval

```bash
python test_rag.py
```

---

## Test MCP

```bash
python test_mcp.py
```

---

## Test CrewAI

```bash
python test_crewai_llm.py
```

---

## Launch Application

```bash
streamlit run app.py
```

Open:

```text
http://localhost:8501
```

---

# Sample Questions

```text
What is the leave policy?
```

```text
How do I reset my password?
```

```text
What is the escalation process for P1 incidents?
```

```text
Who manages Project Phoenix?
```

```text
What are the Angular coding standards?
```

---

# Expected Output

The application displays:

- Retrieved Context
- MCP Data
- CrewAI Agent Execution
- Final Answer
- RAGAS Metrics

---

# Screenshots Included

The submission includes screenshots demonstrating:

1. Application Startup
2. RAG Retrieval Process
3. MCP Server Interaction
4. CrewAI Agent Workflow
5. RAGAS Evaluation Results
6. Final Generated Output

---

# Challenges Faced

- CrewAI Version Compatibility
- ChromaDB Installation Issues
- Anthropic Model Configuration
- Streamlit Frontend Errors
- RAGAS Dependency Conflicts

---

# Learnings

- Agentic AI Design Patterns
- Multi-Agent Systems
- RAG Architecture
- MCP Protocol
- Vector Databases
- AI Evaluation Frameworks

---

# Future Enhancements

- GitHub MCP Integration
- Jira MCP Integration
- PDF Upload Support
- User Authentication
- Role-Based Access Control
- Real-Time Knowledge Synchronization

---

# Conclusion

The Enterprise Knowledge Assistant successfully demonstrates:

✅ CrewAI Implementation

✅ Retrieval Augmented Generation

✅ MCP Server Integration

✅ RAGAS Evaluation

✅ Streamlit User Interface

The project fulfills all mandatory requirements specified in the L3 Agentic AI Project Submission guidelines.

---

# Author

Ganesh Dhokale

Technical Specialist

L3 Agentic AI Project Submission