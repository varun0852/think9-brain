# Think9 Brain

### Institutional Memory & Decision Intelligence

Think9 Brain is an AI-powered institutional memory layer designed for organizations operating across multiple brands.

It helps teams retrieve organizational knowledge, past decisions, SOPs, and brand context in seconds — turning scattered information into actionable decision context.

Built as a prototype for the **Think9 AI & Intelligence Challenge**.

---

## Problem

As an organization scales across 30+ brands, institutional knowledge becomes fragmented across documents, decisions, SOPs, vendor records, meeting notes, and brand histories.

The bottleneck is not simply finding information.

It is **decision rediscovery**.

Teams repeatedly spend time asking:

- Have we dealt with this before?
- Why did we make that decision?
- What did we learn previously?
- Which SOP or precedent should guide the next decision?

Think9 Brain addresses this by creating a centralized organizational knowledge layer.

---

## Solution

Think9 Brain follows a grounded retrieval-and-reasoning workflow:

    Internal Documents
            ↓
    Document Ingestion
            ↓
    Chunking + Metadata
            ↓
    Semantic Embeddings
            ↓
    FAISS Knowledge Layer
            ↓
    Query Retrieval
            ↓
    Relevance Gate
            ↓
    Groq LLM
            ↓
    Grounded Answer
            ↓
    Evidence + Sources
            ↓
    Human Decision

The system is intentionally designed so that the LLM reasons over retrieved organizational evidence instead of relying only on its general knowledge.

If relevant information cannot be found, the system safely declines to answer rather than inventing information.

---

## Prototype Capabilities

- PDF and TXT document ingestion
- Automatic document type detection
- Brand-aware metadata extraction
- Semantic document chunking
- Sentence Transformer embeddings
- FAISS vector search
- Relevance-based retrieval
- Groq-powered reasoning
- Grounded responses
- Source attribution
- Unknown-information rejection
- Streamlit interface
- Automated test coverage

---

## Example

### Question

> Why did we choose Vendor Y?

### System behavior

Think9 Brain retrieves the relevant organizational knowledge and explains that Vendor Y was selected because it offered a lower minimum order quantity and shorter lead time.

It also connects the decision to Brand A's initial validation phase, where flexibility and lower inventory commitments were prioritized.

The response includes the supporting source documents.

---

## Architecture

    THINK9 BRAIN
         │
         ▼
    ┌──────────────────┐
    │  Internal Data   │
    │                  │
    │ SOPs             │
    │ Decisions        │
    │ Brand History    │
    │ Vendor Documents │
    └────────┬─────────┘
             │
             ▼
    ┌──────────────────┐
    │ Document Parser  │
    └────────┬─────────┘
             │
             ▼
    ┌──────────────────┐
    │ Chunking +       │
    │ Metadata         │
    └────────┬─────────┘
             │
             ▼
    ┌──────────────────┐
    │ Embeddings       │
    │ Sentence         │
    │ Transformers     │
    └────────┬─────────┘
             │
             ▼
    ┌──────────────────┐
    │ FAISS Knowledge  │
    │ Layer            │
    └────────┬─────────┘
             │
             │
       User Question
             │
             ▼
    ┌──────────────────┐
    │ Semantic         │
    │ Retrieval        │
    └────────┬─────────┘
             │
             ▼
    ┌──────────────────┐
    │ Relevance Gate   │
    └────────┬─────────┘
             │
       ┌─────┴─────┐
       │           │
    Relevant    Not Relevant
       │           │
       ▼           ▼
    ┌──────────┐  Safe Fallback
    │ Groq LLM │
    └────┬─────┘
         │
         ▼
    Grounded Answer
         │
         ▼
    Evidence + Sources
         │
         ▼
    Human Decision

---

## Tech Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| LLM | Groq |
| Embeddings | Sentence Transformers |
| Vector Search | FAISS |
| Language | Python |
| Document Processing | PyPDF2 |
| Testing | Pytest |

---

## Project Structure

    think9-brain/
    │
    ├── app.py
    ├── build_index.py
    ├── requirements.txt
    ├── .env.example
    ├── README.md
    │
    ├── data/
    │   └── Sample organizational documents
    │
    ├── src/
    │   ├── agent.py
    │   ├── chunker.py
    │   ├── knowledge.py
    │   ├── metadata.py
    │   ├── parser.py
    │   └── retriever.py
    │
    └── tests/
        ├── test_agent.py
        ├── test_ingestion.py
        └── test_reterival.py

---

## Running Locally

### 1. Clone the repository

    git clone (https://github.com/varun0852/think9-brain.git)
    cd think9-brain

### 2. Create a virtual environment

    python -m venv .venv

Activate it on Windows:

    .venv\Scripts\Activate.ps1

### 3. Install dependencies

    pip install -r requirements.txt

### 4. Configure environment variables

Copy:

    .env.example

to:

    .env

Then add your Groq API key.

The `.env` file is intentionally excluded from Git.

### 5. Build the knowledge index

    python build_index.py

### 6. Run the application

    streamlit run app.py

The application will open in your browser through Streamlit.

---

## Testing

The prototype currently has automated tests covering:

- Agent responses
- SOP retrieval
- Unknown-information rejection
- Document extraction
- Chunking
- Semantic retrieval
- Unrelated-question rejection
- Relevance filtering

Current result:

    8 passed

The tests validate both the retrieval layer and the end-to-end agent behavior.

---

## Design Principles

### 1. Grounded over Generative

The LLM should reason over organizational evidence rather than fabricate organizational knowledge.

### 2. Retrieval is the Memory

The model is not treated as the organization's memory.

The knowledge layer is.

This allows new organizational documents to become searchable without retraining the LLM.

### 3. Human-in-the-loop

Think9 Brain accelerates decision-making but does not replace business ownership.

The system provides:

    Context → Evidence → Reasoning

The responsible team makes the final decision.

### 4. Safe Failure

When relevant organizational knowledge is unavailable, the system should say so rather than invent an answer.

The prototype uses a relevance threshold to prevent weakly related documents from being presented as evidence.

### 5. Brand-aware Knowledge

Documents can be associated with the relevant brand through metadata extraction.

For example:

    vendor_decision.txt → Brand A
    brand_history.txt   → Brand A
    launch_sop.txt      → All Brands

This allows the knowledge layer to distinguish brand-specific context from organization-wide knowledge.

---

## 30-Day Production MVP Roadmap

### Week 1 — Foundation

- Connect core internal data sources
- Establish metadata schema
- Establish access-control foundations
- Expand document ingestion

### Week 2 — Intelligence Layer

- Move to a production vector database
- Build a retrieval evaluation dataset
- Improve source attribution
- Add hallucination safeguards
- Improve retrieval monitoring

### Week 3 — Agent Workflows

- Decision-history workflows
- SOP and policy retrieval
- Cross-brand knowledge retrieval
- Human approval checkpoints
- Operational query routing

### Week 4 — Pilot

- Pilot with 2–3 brands
- Measure retrieval quality
- Measure time-to-answer
- Collect user feedback
- Tune workflows
- Prepare for scale across the portfolio

---

## Future Direction

The prototype starts as an institutional memory system.

At production scale, the same intelligence layer can expand into:

- Consumer intelligence
- Supply-chain intelligence
- Vendor and procurement decisions
- Product development
- Brand operations
- Customer feedback
- Cross-brand learning
- Organizational decision support

The long-term goal is to make Think9's accumulated organizational experience accessible at the moment a decision is being made.

---

## Measuring Business Impact

The most important metric is not chatbot usage.

It is:

> **Time from question → decision-ready context**

Supporting metrics can include:

- Time spent searching for internal information
- Repeated work and repeated questions
- Retrieval accuracy
- Source coverage
- Cross-brand reuse of prior learning
- Knowledge loss when people or teams change
- Time from operational question to actionable context

The objective is simple:

> **Reduce the time teams spend rediscovering information so they can spend more time acting on it.**

---

## Why This Matters at Think9

Think9 is building multiple consumer brands simultaneously.

That creates an opportunity to treat organizational knowledge as a shared strategic asset rather than isolated information belonging to individual teams or brands.

Think9 Brain is designed around that idea:

    Brand A learns something
            ↓
    Knowledge becomes searchable
            ↓
    Think9 Brain preserves the context
            ↓
    Brand B encounters a similar problem
            ↓
    The organization can reuse the learning

The result is a system where learning can compound across the portfolio.

---

## Prototype Status

The current prototype demonstrates:

    Document ingestion        ✅
    Chunking                   ✅
    Semantic embeddings       ✅
    FAISS retrieval            ✅
    Brand-aware metadata       ✅
    Relevance filtering        ✅
    Groq reasoning             ✅
    Grounded answers           ✅
    Source attribution         ✅
    Safe unknown handling      ✅
    Streamlit interface        ✅
    Automated testing          ✅

Current automated test result:

    8 passed

---

## Contact

**Varun**

📧 Email: diwakarvarun752@gmail.com  
📱 Phone: +91 9818067051  
🔗 LinkedIn: www.linkedin.com/in/varun-a87781274

---

## Challenge Submission

Built for the **Think9 AI & Intelligence Challenge**.

### Think9 Brain

**Institutional Memory & Decision Intelligence**

> Every decision teaches the organization. Think9 Brain makes sure the next decision can learn from it.

**Built by Varun**
