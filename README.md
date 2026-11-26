# Botts Closet

An agentic AI system for generating structured, mathematically rigorous,
and pedagogically meaningful lecture notes.

> [!WARNING]
> **Version 0 — Preliminary Release**
>
> This is the primary, experimental version of Botts Closet. The project
> is currently under active development, and its outputs are not guaranteed
> to be mathematically correct or pedagogically satisfactory.
>
> The architecture, prompts, tools, and evaluation mechanisms will undergo
> further development and experimentation. The final version will be
> released only after I am satisfied with its mathematical accuracy,
> pedagogical quality, reliability, and overall performance.
>
> Until then, all generated lecture notes should be independently verified.

## 1. About the Project

Botts Closet is an experimental agentic AI system designed to generate
short, structured lecture notes on mathematical topics.

Named in tribute to the mathematician Raoul Bott, the project explores
how large language models, multi-agent workflows, external knowledge
retrieval, and iterative refinement can be combined to produce
high-quality mathematical educational material.

Rather than relying on a single prompt to generate lecture notes,
Botts Closet decomposes the task into several specialized stages,
each with a distinct responsibility.

The long-term objective is to extend the system to topics in mathematics,
physics, and computer science.

## 2. Pedagogical Philosophy

The project is motivated by the principle that mathematical concepts
are best understood through examples.

A formal definition alone is often insufficient for developing
a meaningful understanding of a mathematical object. Understanding
also requires recognizing what satisfies the definition and what
does not.

Whenever appropriate, Botts Closet aims to organize mathematical
concepts according to the following structure:

1. **Definition:** Introduce the concept with mathematical precision.
2. **Example:** Provide an object satisfying the definition.
3. **Non-example:** Provide an object that does not satisfy the definition,
   explaining why it fails.
4. **Exercise:** Encourage the reader to construct another example
   and another non-example independently.

This approach is intended to promote active learning rather than
passive consumption of mathematical information.

Examples and non-examples should be mathematically meaningful rather
than artificially introduced merely to satisfy a structural requirement.

## 3. Agentic Architecture

Botts Closet adopts a modular architecture consisting of four
specialized agents and an orchestrator.

```mermaid
flowchart TD
    T[Mathematical Topic] --> P[Planner]
    P --> W[Writer]
    W --> C[Critic]
    P --> C
    W --> R[Reviser]
    C --> R
    R --> F[Final Lecture Notes]

    S[Shared Web Search Tool] -.-> W
    S -.-> C
```

### 3.1. Planner

The planner is responsible for developing a structured plan for
the lecture notes.

Its responsibilities include:

- Identifying the mathematical concepts to be covered.
- Selecting relevant definitions.
- Planning examples and non-examples.
- Incorporating exercises.
- Organizing the material into a coherent sequence.
- Maintaining the prescribed length of the lecture notes.

The planner produces instructions for the writer rather than
generating the lecture notes itself.

### 3.2. Writer

The writer is responsible for generating the initial draft
of the lecture notes based on the instructions provided by
the planner.

Its responsibilities include:

- Following the planner's instructions.
- Presenting mathematical definitions clearly.
- Providing meaningful examples and non-examples.
- Explaining mathematical concepts.
- Constructing exercises.
- Maintaining coherence throughout the document.

The writer is designed to use external mathematical resources
through a shared web-search tool.

### 3.3. Critic

The critic is responsible for evaluating the draft generated
by the writer.

Its responsibilities include:

- Checking mathematical correctness.
- Checking logical consistency.
- Identifying missing or incorrect definitions.
- Evaluating examples and non-examples.
- Assessing the clarity of mathematical explanations.
- Checking adherence to the planner's instructions.
- Identifying claims that require external verification.

The critic is designed to use web search to obtain external
evidence for mathematical claims.

The critic produces a structured critique rather than rewriting
the lecture notes itself.

### 3.4. Reviser

The reviser is responsible for refining the initial draft
using the feedback provided by the critic.

Its responsibilities include:

- Correcting mathematical and logical errors.
- Addressing missing or inadequate explanations.
- Improving examples and non-examples.
- Resolving issues identified by the critic.
- Preserving mathematically correct material.
- Producing the revised lecture notes.

### 3.5. Orchestrator

The orchestrator coordinates the execution of the agents
and manages the flow of information between them.

The intended workflow is:

```text
Topic
  |
  v
Planner
  |
  v
Writer
  |
  v
Critic
  |
  v
Reviser
  |
  v
Final Lecture Notes
```

## 4. External Knowledge Retrieval

Large language models can generate mathematically incorrect
statements, even when their responses appear convincing.

To address this limitation, Botts Closet introduces a shared
web-search capability through the Ollama Web Search API.

```mermaid
flowchart TD
    S[Shared Web Search Tool]
    W[Writer] --> S
    C[Critic] --> S
    S --> O[Ollama Web Search API]
    O --> E[External Evidence]
    E --> W
    E --> C
```

The writer and critic have different intended uses for
external information:

| Agent | Purpose of web search |
|-------|-----------------------|
| Writer | Retrieve relevant mathematical information and supporting material. |
| Critic | Verify mathematical claims and identify potential errors. |

The web-search functionality is implemented independently of
the agents so that it can be reused and extended.

Version 0 includes a tested web-search utility and preliminary
experiments in evidence-assisted mathematical verification.

Fully autonomous search-query generation, source selection,
tool calling, and systematic mathematical verification remain
areas of ongoing development.

## 5. Project Structure

```text
botts-closet/
├── README.md
├── requirements.txt
├── environment.yml
├── .env.example
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── planner.py
│   ├── writer.py
│   ├── critic.py
│   ├── reviser.py
│   ├── agent.py
│   │
│   └── tools/
│       ├── __init__.py
│       └── web_search.py
│
├── notebooks/
│   └── 01_version_trial.ipynb
│
└── examples/
```

## 6. Technologies

Version 0 uses the following technologies:

| Technology | Purpose |
|------------|---------|
| Python | Primary programming language |
| AISuite | Unified interface for language models |
| Ollama | Local large language model inference |
| Qwen3 (8B) | Language model used in preliminary experiments |
| Ollama Web Search API | External knowledge retrieval |
| python-dotenv | Environment variable management |
| Jupyter Notebook | Experimentation and testing |
| Conda | Environment and dependency management |

Although Version 0 primarily uses Ollama, the long-term
objective is to support multiple language models and providers.

## 7. Installation

### 7.1. Clone the repository

```bash
git clone https://github.com/vaishampayan1729/botts-closet.git

cd botts-closet
```

### 7.2. Create the Conda environment

```bash
conda env create -f environment.yml
```

Activate the environment:

```bash
conda activate botts-closet
```

Alternatively, install the dependencies using pip:

```bash
pip install -r requirements.txt
```

### 7.3. Install Ollama

Install Ollama by following the instructions available at:

https://ollama.com

Download the language model used in the preliminary experiments:

```bash
ollama pull qwen3:8b
```

Start the Ollama server if it is not already running:

```bash
ollama serve
```

### 7.4. Configure environment variables

Create a local `.env` file:

```bash
cp .env.example .env
```

Add your Ollama API key:

```env
OLLAMA_API_KEY=your_ollama_api_key_here
```

An Ollama API key is required for web search.
Local model inference does not ordinarily require an API key.

The `.env` file must not be committed to version control.

## 8. Experimentation

The notebook

```text
notebooks/01_version_trial.ipynb
```

contains preliminary experiments involving:

- Individual agent testing.
- Lecture-note generation.
- Mathematical criticism.
- Web-search integration.
- Evidence-assisted verification of mathematical claims.

For example, the shared web-search tool can be tested using:

```python
from src.tools.web_search import search_web

results = search_web("fundamental group of the figure eight")

for result in results.results:
    print(result.title)
    print(result.url)
```

These experiments form the basis for the subsequent
development of Botts Closet.

## 9. Evaluation

The performance of Botts Closet will be evaluated along
several dimensions:

| Criterion | Description |
|-----------|-------------|
| Mathematical correctness | Accuracy of definitions, statements, and arguments. |
| Logical consistency | Absence of contradictions and invalid deductions. |
| Pedagogical quality | Effectiveness of explanations and organization. |
| Examples | Correctness and relevance of examples. |
| Non-examples | Correctness and explanatory value of non-examples. |
| Exercises | Relevance and educational value of exercises. |
| Source reliability | Quality and relevance of external mathematical sources. |
| Plan adherence | Extent to which the writer follows the planner's instructions. |
| Revision quality | Effectiveness of revisions in correcting identified problems. |
| Computational efficiency | Execution time and resource consumption. |

A systematic evaluation framework will be developed as
the project progresses.

## 10. Current Limitations

Version 0 is an experimental implementation and has
several limitations:

- Large language models may produce incorrect mathematical statements.
- The planner may introduce errors that propagate to subsequent agents.
- The critic may fail to identify errors or introduce new ones.
- Web-search results may be incomplete, irrelevant, or unreliable.
- External evidence does not guarantee mathematical correctness.
- Autonomous tool usage is not yet fully developed.
- Local language model inference can be computationally expensive.
- The system does not currently provide formal mathematical verification.
- The overall architecture has not yet undergone systematic benchmarking.

The purpose of Version 0 is to establish a foundation for
investigating and addressing these limitations.

## 11. Development Roadmap

The following roadmap represents the intended direction
of the project rather than a fixed release schedule.

### Version 0 — Preliminary Implementation

- Modular multi-agent architecture.
- Local language model inference using Ollama.
- Planner, Writer, Critic, and Reviser components.
- Shared web-search utility.
- Preliminary evidence-assisted verification experiments.
- Notebook-based testing.

### Future Development

- [ ] Autonomous tool calling.
- [ ] Intelligent search-query generation.
- [ ] Web-page retrieval and source selection.
- [ ] Mathematical source reliability assessment.
- [ ] Iterative criticism and revision.
- [ ] Support for multiple language model providers.
- [ ] Retrieval-augmented generation (RAG).
- [ ] Mathematical reference libraries.
- [ ] Structured mathematical claim extraction.
- [ ] Automated evaluation and benchmarking.
- [ ] LaTeX and PDF output.
- [ ] Computational and symbolic verification.
- [ ] Formal mathematical verification where applicable.
- [ ] Improved computational efficiency.
- [ ] Extension to physics and computer science.

The final release will depend on the results of these
experiments and the overall quality of the generated
educational material.

## 12. Acknowledgements

The project is named in tribute to Raoul Bott and his
contributions to mathematics.

The initial development of Botts Closet has also been
influenced by Andrew Ng's Agentic AI course and its
approach to decomposing complex tasks into specialized
agentic workflows.

---

**Botts Closet — An ongoing exploration of agentic AI,
mathematical reasoning, and education.**