# Research Engine

## Overview

An open-source, agent-agnostic research infrastructure that enables AI agents
to discover, explore, analyze, and organize scholarly knowledge across external
literature databases and personal research environments.

Rather than building another standalone AI research assistant, the goal is to
provide a unified set of capabilities that existing agents can leverage
through standardized interfaces.

## Motivation

The academic research ecosystem consists of many powerful but fragmented tools
for literature discovery, citation exploration, reference management,
knowledge management, and research development.

This project aims to connect these tools and resources to support a more
integrated, continuous, and agent-assisted research workflow.

## Objectives

- Unify access to scholarly literature and metadata across multiple providers.
- Enable citation-based and semantic literature exploration.
- Integrate with personal research tools such as Zotero and Obsidian.
- Support persistent, context-aware research workflows.
- Assist with mapping research landscapes, identifying research gaps, and
  formulating research questions.
- Enable evidence-backed, traceable, and reproducible research.
- Remain independent of specific agents, models, and platforms.

## Design Principles

- **Agent-agnostic:** Compatible with different agents, models, and frameworks.
- **MCP-first:** Provide standardized, agent-native access to capabilities.
- **Modular:** Support extensible providers, integrations, and research tools.
- **Local-first:** Prioritize user ownership and control of research data.
- **Evidence-driven:** Ground findings and conclusions in verifiable sources.
- **Interoperable:** Complement existing research tools rather than replace them.
- **Reproducible:** Preserve sources, search history, and research provenance.

## Architecture

```mermaid
flowchart TD
    A[AI Agents / Applications] <--> B[MCP / SDK / CLI / API]
    B <--> C[Research Engine]

    C <--> D[Literature Discovery]
    C <--> E[Graph Exploration]
    C <--> F[Document Retrieval]
    C <--> G[Evidence Extraction]
    C <--> H[Research Workspaces]

    D <--> I[Scholarly Data Providers]
    E <--> I
    F <--> I

    C <--> J[Personal Research Integrations]
    J <--> K[Zotero]
    J <--> L[Obsidian]
    J <--> M[GitHub / Local Files]

    C <--> N[Persistence and Indexing]
```

The research engine provides the underlying infrastructure and capabilities.
Reasoning, orchestration, and interaction can be handled by external agents.

## Core Capabilities

### Literature Discovery

- Federated search across scholarly databases.
- Keyword and semantic search.
- Metadata normalization.
- Paper identification and deduplication.
- Search filtering and relevance ranking.
- Open-access availability discovery.

### Literature Exploration

- Forward and backward citation traversal.
- Related paper discovery.
- Author and topic exploration.
- Citation network construction.
- Research theme identification.
- Foundational and influential paper discovery.
- Cross-disciplinary exploration.

### Document Retrieval and Analysis

- Abstract and metadata retrieval.
- Full-text and PDF retrieval where accessible.
- Document parsing and indexing.
- Section-level retrieval.
- Methodology, dataset, finding, and limitation extraction.
- Evidence-backed paper comparison.
- Source and citation verification.

### Research Management

- Search and retrieve personal literature.
- Create and manage Zotero collections.
- Import papers and available attachments.
- Manage tags, annotations, and notes.
- Detect duplicate library entries.
- Generate linked Markdown research artifacts.
- Integrate with existing personal knowledge management systems.

### Research Workspaces

- Persistent research context.
- Research questions and hypotheses.
- Search and exploration history.
- Relevant literature collections.
- Evidence and findings.
- Identified limitations and potential research gaps.
- Candidate datasets and methodologies.
- Open questions and future directions.

### Research Knowledge Graph

Represent scholarly knowledge as interconnected entities rather than simply
a collection of documents.

Potential entities:

- Papers
- Authors
- Institutions
- Topics
- Research problems
- Research questions
- Methods
- Models
- Datasets
- Findings
- Limitations
- Hypotheses

Potential relationships:

| Source | Relationship | Target |
|---|---|---|
| Paper | CITES | Paper |
| Paper | USES | Dataset |
| Paper | IMPLEMENTS | Method |
| Paper | ADDRESSES | Problem |
| Paper | REPORTS | Finding |
| Paper | IDENTIFIES | Limitation |
| Finding | SUPPORTS | Finding |
| Finding | CONTRADICTS | Finding |
| Author | INVESTIGATES | Topic |
| Research Question | SUPPORTED_BY | Evidence |

Extracted and inferred relationships should retain source provenance and
distinguish documented findings from agent-generated interpretations.

## Data Providers

| Provider | Primary Purpose | Priority |
|---|---|---|
| [OpenAlex](https://openalex.org/) | Scholarly metadata and knowledge graph | High |
| [Semantic Scholar](https://www.semanticscholar.org/) | Literature and citation exploration | High |
| [Crossref](https://www.crossref.org/) | DOI resolution and metadata | High |
| [Unpaywall](https://unpaywall.org/) | Open-access discovery | High |
| [PubMed](https://pubmed.ncbi.nlm.nih.gov/) | Biomedical and neuroscience literature | High |
| [arXiv](https://arxiv.org/) | Preprints and computational research | Medium |
| [Europe PMC](https://europepmc.org/) | Life sciences literature and full text | Medium |
| [OpenCitations](https://opencitations.net/) | Open citation data | Medium |
| [OpenReview](https://openreview.net/) | ML research and peer reviews | Medium |
| [DataCite](https://datacite.org/) | Research datasets and artifacts | Medium |
| [Google Scholar](https://scholar.google.com/) | Broad literature discovery | Exploratory |
| [ResearchRabbit](https://www.researchrabbit.ai/) | Literature mapping and recommendations | Exploratory |

Provider selection should consider coverage, API availability, access
restrictions, rate limits, cost, and licensing.

## Personal Research Integrations

| Integration | Purpose |
|---|---|
| Zotero | Literature and reference management |
| Obsidian | Personal knowledge management |
| GitHub | Research artifacts, code, and version control |
| Local Filesystem | Documents, notes, and research data |
| BibTeX / CSL | Citation and bibliography interoperability |

Existing tools should remain the sources of truth for the information they
manage. The research engine should connect and extend their capabilities
rather than replace them.

## Agent Integration

### Interfaces

- Model Context Protocol (MCP)
- Python SDK
- Command-line interface (CLI)
- REST API (optional)

### Potential MCP Tools

#### Discovery

- `search_papers`
- `get_paper`
- `get_related_papers`
- `get_author`
- `search_datasets`

#### Exploration

- `get_references`
- `get_citations`
- `explore_graph`
- `get_citation_context`

#### Retrieval and Analysis

- `read_paper`
- `search_fulltext`
- `get_paper_section`
- `get_paper_evidence`
- `compare_papers`

#### Research Management

- `search_library`
- `list_collections`
- `create_collection`
- `save_papers`
- `tag_paper`
- `annotate_paper`

#### Research Context

- `create_workspace`
- `get_research_context`
- `update_research_context`
- `save_finding`
- `save_research_question`
- `get_exploration_history`

### Agent Skills

Complement MCP tools with reusable skills that guide agents through
higher-level research workflows.

| Skill | Purpose |
|---|---|
| Literature Review | Discover, screen, compare, and synthesize literature |
| Landscape Mapping | Identify research themes and relationships |
| Research Gap Exploration | Investigate limitations and unresolved problems |
| Problem Formulation | Develop evidence-backed research problems |
| Question Formulation | Develop and refine research questions |
| Dataset Discovery | Identify relevant research datasets |
| Methodology Review | Explore and compare experimental approaches |
| Library Management | Organize literature and research materials |

MCP provides the capabilities, while skills provide guidance on how to
effectively combine those capabilities.

## Example Workflow

1. User introduces a broad research interest or problem.
2. Agent searches existing personal literature and external scholarly sources.
3. Agent identifies foundational papers, reviews, and research themes.
4. Agent explores citation networks and related works.
5. Agent identifies recurring methodologies, datasets, and limitations.
6. User and agent collaboratively refine research directions.
7. Agent investigates specific problems and potential research questions.
8. Relevant papers are organized into Zotero collections.
9. Findings and research questions are documented in Markdown.
10. Research context is preserved for future exploration.

The workflow should support iterative, nonlinear research rather than
requiring a rigid sequence of steps.

## Proposed Technical Stack

| Component | Technology |
|---|---|
| Language | Python |
| MCP Server | FastMCP |
| Data Models | Pydantic |
| HTTP Clients | HTTPX / asyncio |
| Zotero Integration | PyZotero |
| Persistence | SQLite |
| Full-Text Search | SQLite FTS5 |
| Document Parsing | PyMuPDF |
| Graph Processing | NetworkX |
| Semantic Search | Embedding models (optional) |
| CLI | Typer |
| REST API | FastAPI (optional) |
| Graph Database | Neo4j (optional) |
| Package Management | uv |
| Testing | pytest |

The initial implementation should minimize infrastructure dependencies and
introduce additional complexity only when justified.

## Proposed Repository Structure

```text
research-engine/
├── src/
│   └── research_engine/
│       ├── providers/
│       ├── integrations/
│       ├── search/
│       ├── graph/
│       ├── documents/
│       ├── workspaces/
│       ├── models/
│       ├── storage/
│       ├── mcp/
│       └── cli/
├── skills/
├── tests/
├── benchmarks/
├── examples/
├── docs/
├── README.md
└── pyproject.toml
```

## Development Roadmap

### Phase 1: Unified Literature Engine (MVP)

- [ ] Investigate existing solutions and implementations.
- [ ] Define a normalized scholarly data schema.
- [ ] Implement OpenAlex provider.
- [ ] Implement Semantic Scholar provider.
- [ ] Implement federated literature search.
- [ ] Implement paper deduplication.
- [ ] Implement citation and reference retrieval.
- [ ] Implement Zotero read/write integration.
- [ ] Expose core capabilities through MCP.
- [ ] Test integration with existing agents.

### Phase 2: Literature Exploration Engine

- [ ] Citation graph construction and traversal.
- [ ] Related paper discovery.
- [ ] Search ranking and filtering.
- [ ] Open-access document discovery.
- [ ] Full-text retrieval and parsing.
- [ ] Caching and persistent indexing.
- [ ] Retrieval evaluation and benchmarking.

### Phase 3: Research Workspaces

- [ ] Persistent research context.
- [ ] Research questions and hypotheses.
- [ ] Exploration history and provenance.
- [ ] Structured evidence tracking.
- [ ] Markdown and Obsidian integration.
- [ ] Reusable agent skills.
- [ ] Cross-agent research continuity.

### Phase 4: Scientific Knowledge Graph

- [ ] Structured methodology extraction.
- [ ] Dataset and model identification.
- [ ] Finding and limitation extraction.
- [ ] Entity and relationship resolution.
- [ ] Cross-disciplinary relationship discovery.
- [ ] Evidence-backed research gap exploration.
- [ ] Optional interactive graph visualization.

## Research and Engineering Challenges

| Challenge | Relevant Domain |
|---|---|
| Heterogeneous scholarly data integration | Information integration |
| Paper identification and deduplication | Entity resolution |
| Literature retrieval and ranking | Information retrieval |
| Related paper discovery | Semantic search and graph ML |
| Scientific document understanding | NLP |
| Methodology and finding extraction | Information extraction |
| Research relationship modeling | Knowledge representation |
| Research gap exploration | Knowledge discovery |
| Agent reliability and effectiveness | Agent evaluation |

## Reliability and Research Integrity

- Preserve source provenance and persistent identifiers.
- Associate extracted findings with supporting passages.
- Distinguish author-reported findings from agent interpretations.
- Distinguish documented limitations from inferred research gaps.
- Track search strategies and exploration history.
- Respect licensing, copyright, and document access restrictions.
- Prevent duplicate literature imports.
- Support user oversight of persistent modifications.
- Communicate uncertainty and incomplete literature coverage.
- Avoid treating absence of retrieved evidence as evidence of absence.

## Evaluation

Potential evaluation dimensions include:

- Literature retrieval relevance.
- Literature retrieval coverage.
- Metadata accuracy and completeness.
- Paper deduplication accuracy.
- Citation relationship accuracy.
- Evidence extraction accuracy.
- Citation and source grounding.
- Agent tool-use effectiveness.
- Research workflow reproducibility.
- API latency and cost.
- User utility and research efficiency.

Evaluation should compare the system against individual providers,
existing research tools, and conventional agent-based search workflows.

## Related Tools and Projects

### Research Platforms

- [Google Scholar](https://scholar.google.com/)
- [Semantic Scholar](https://www.semanticscholar.org/)
- [OpenAlex](https://openalex.org/)
- [ResearchRabbit](https://www.researchrabbit.ai/)
- [Connected Papers](https://www.connectedpapers.com/)
- [Litmaps](https://www.litmaps.com/)
- [Elicit](https://elicit.com/)
- [Scite](https://scite.ai/)

### Personal Research Tools

- [Zotero](https://www.zotero.org/)
- [Better BibTeX](https://retorque.re/zotero-better-bibtex/)
- [Obsidian](https://obsidian.md/)
- [ORCID](https://orcid.org/)
- [Open Science Framework](https://osf.io/)

### Agent-Native Implementations

- [Scholar MCP](https://liyux3.github.io/scholar-mcp/)
- [Academic MCP](https://github.com/veale/academic-mcp)
- [ScholarMCP](https://github.com/lstudlo/scholarmcp)
- [OpenAlex MCP](https://github.com/ourresearch/openalex-mcp-server)

### Standards and Documentation

- [Model Context Protocol](https://modelcontextprotocol.io/)
- [OpenAlex API](https://docs.openalex.org/)
- [Semantic Scholar API](https://api.semanticscholar.org/api-docs/)
- [Zotero Web API](https://www.zotero.org/support/dev/web_api/v3/start)
- [Crossref REST API](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Unpaywall API](https://unpaywall.org/products/api)

## Distribution and Release

### Distribution

| Platform | Purpose | Priority |
|---|---|---|
| GitHub | Source code, development, issues, releases | Immediate |
| PyPI | Python SDK, CLI, and MCP server distribution | High |
| MCP Registry | MCP server discovery and adoption | High |
| GitHub Pages | Documentation and usage examples | Later |
| Docker / GHCR | Self-hosted and remote deployments | Later |
| Conda-forge | Scientific Python ecosystem | Optional |

### Release Process

- **uv** for dependency management, development, and packaging.
- **GitHub Actions** for automated testing, building, and publishing.
- **Semantic Versioning** (`v0.1.0`, `v0.2.0`, ...).
- **PyPI Trusted Publishing** for tokenless publication from GitHub Actions.
- **GitHub Releases** for release notes and artifacts.

A version tag triggers: lint → test → build → publish to PyPI → GitHub
Release. MCP Registry registration follows once the MCP server exists.

### End-User Installation

One Python package supporting three interfaces:

| Interface | Command |
|---|---|
| SDK | `uv add inquisio` |
| CLI | `uv tool install inquisio` |
| MCP server | `uvx inquisio mcp` |

### Setup Checklist

- [x] Verify GitHub and PyPI name availability (`inquisio` reserved with a `0.0.1` placeholder).
- [x] Initialize with `uv init --package`.
- [x] Configure `pyproject.toml` and `src/` layout.
- [x] Select an open-source license (MIT).
- [x] Configure Ruff, pytest, and GitHub Actions CI.
- [ ] Develop a functional MVP.
- [x] Configure PyPI Trusted Publishing.
- [ ] Release `v0.1.0`.
- [ ] Register with the MCP Registry.

## Open Questions

- How does this project differentiate itself from existing research MCP servers?
- Which literature providers offer the best complementary coverage?
- How should papers and their different published versions be represented?
- How much research state should the engine manage directly?
- Should research workspaces be database-backed, file-based, or hybrid?
- How should retrieved and agent-inferred knowledge be represented differently?
- How can literature exploration avoid reinforcing citation and popularity bias?
- How should research gap exploration be evaluated?
- Which capabilities belong in deterministic tools versus agent skills?
- When would dedicated semantic search or graph infrastructure be justified?

## Long-Term Vision

Develop an interoperable research infrastructure that supports the full
research lifecycle, from initial curiosity and literature discovery to
problem formulation, experimentation, and knowledge development.

The system should enable researchers to build cumulative, interconnected
knowledge over time while remaining in control of their research data,
tools, and workflows.
