# VERITYOPS

**AI Reliability, Evaluation & Security Platform**

VERITYOPS is a developer-focused platform designed to help teams monitor, evaluate, investigate, and improve the reliability and security of AI applications.

It aims to identify issues such as unsupported claims, contradictions, irrelevant responses, prompt-injection attempts, and sensitive-information exposure—and provide evidence that helps developers investigate what happened.

> **Project status:** Proposed / research and architecture phase. Features and model performance are not yet implemented or validated.

## Project goals

- Capture approved AI application requests, responses, retrieved context, and trace metadata.
- Evaluate response relevance and whether claims are supported by supplied reference material.
- Identify contradictions and potentially unsupported claims.
- Detect selected security indicators, including prompt-injection patterns and possible PII exposure.
- Provide trace-level investigations with supporting evidence and evaluator limitations.
- Benchmark checks using labelled datasets, precision, recall, F1-score, false-positive rates, and latency.

## Planned capabilities

| Module | Purpose |
|---|---|
| AI Observability | Capture traces, request/response metadata, latency, and errors |
| AI Evaluation | Assess relevance, evidence support, contradictions, and missing information |
| AI Security | Identify selected prompt-injection patterns and sensitive-data risks |
| Regression Monitoring | Compare evaluations across prompt, model, and retrieval versions |
| Failure Investigation | Present traces, findings, supporting evidence, and investigation guidance |

## System architecture flowchart

The following diagram shows the planned end-to-end flow. It is an intended architecture, not an implemented system.

```mermaid
flowchart TD
    A["Company AI Application<br/>Chatbot · RAG · AI Agent"] --> B["VERITYOPS SDK / HTTP API"]
    B --> C["Authentication · Validation · Redaction"]
    C --> D["Trace Ingestion Service"]
    D --> E[("PostgreSQL<br/>Projects · Traces · Findings")]
    D --> F["Background Job Queue<br/>Redis + Celery"]

    F --> G["Evaluation Orchestrator"]
    G --> H["Evidence & Context Evaluation"]
    G --> I["Relevance Classifier"]
    G --> J["Hugging Face Fine-tuned Models"]
    G --> K["Optional Model Providers<br/>Groq · Gemini"]
    G --> L["Security Checks<br/>Prompt Injection · PII"]

    H --> M["Finding Aggregation & Review"]
    I --> M
    J --> M
    K --> M
    L --> M

    M --> E
    M --> N["Investigation & Alerting Service"]
    N --> O["React Dashboard<br/>Traces · Evidence · Findings · Reports"]
```

### Architecture responsibilities

1. **Integration:** A company's authorised AI application sends selected prompts, responses, reference context, and trace metadata through the SDK or HTTP API.
2. **Ingestion and protection:** The backend authenticates the request, validates its fields, applies configured redaction, and stores the trace.
3. **Asynchronous evaluation:** Redis and Celery dispatch evaluation jobs so ingestion does not need to wait for every model check.
4. **Specialised checks:** The orchestrator runs evidence-support and contradiction checks, relevance classification, security checks, and optional model-assisted evaluation.
5. **Finding aggregation:** Results are combined with their evidence, evaluator version, limitations, and review status. Disagreement between evaluators is preserved rather than hidden by majority voting.
6. **Investigation:** Findings and traces are presented in the dashboard for developer review and follow-up.

## Planned technology stack

The initial implementation is intended to use a modular-monolith architecture.

| Layer | Planned technology |
|---|---|
| Frontend | React, TypeScript, Tailwind CSS |
| Backend API | Python, FastAPI, Pydantic |
| Database | PostgreSQL, pgvector |
| Background processing | Redis, Celery |
| Model development | Hugging Face Transformers, Datasets, PyTorch, PEFT |
| Evaluation tooling | Custom evaluators, DeepEval, Ragas |
| External model providers | Optional Groq and Google Gemini API integrations |
| Security checks | Microsoft Presidio and custom rules |
| Testing | Pytest, Vitest |
| Development and CI | Docker, GitHub Actions |

Technology choices are provisional and will be validated during implementation. External model providers will be optional adapters, not mandatory dependencies. The project will also investigate fine-tuned Hugging Face models for specialised evaluation tasks.

## Model and evaluation strategy

VERITYOPS will not assume that one model can reliably detect every failure type. The planned approach is to combine:

1. **Deterministic checks** for structured outputs, policy rules, and other testable conditions.
2. **Evidence-based evaluation** to compare generated claims with trusted context or reference documents.
3. **Specialised classifiers** for tasks such as relevance and prompt-injection detection.
4. **Optional model-assisted judgement** using locally hosted or external model providers where appropriate.
5. **Investigation and review** that preserves supporting evidence, uncertainty, and evaluator limitations.

Models will be assessed against human-labelled held-out test data. Reports will include precision, recall, F1-score, confusion matrices, false positives, false negatives, and inference latency. Confidence scores will only be shown when their interpretation and calibration have been evaluated.

## Initial MVP

The first demonstrable workflow will:

1. Register a project and issue an API key.
2. Instrument a sample Python AI application using a VERITYOPS SDK.
3. Ingest a request, response, and trusted reference context through an authenticated API.
4. Run relevance and evidence-support checks.
5. Identify a deliberately incorrect, contradictory, unsupported, or irrelevant response.
6. Display the trace, finding, supporting evidence, and suggested investigation steps in a dashboard.

Advanced security checks, drift monitoring, multi-provider support, and alerting will be developed incrementally after the core workflow is validated.

## Repository structure (planned)

```text
verityops/
├── ml/
│   ├── datasets/
│   ├── models/
│   ├── training/
│   ├── evaluation/
│   └── inference/
├── backend/
│   ├── app/
│   ├── api/
│   └── services/
├── frontend/
├── tests/
├── docs/
├── .gitignore
├── README.md
└── requirements.txt
```

The structure may evolve as implementation decisions are tested.


## Architecture and engineering standards

The initial architecture baseline, module boundaries, trust boundaries, request/job flows, operational quality attributes, and failure semantics are documented in [docs/architecture/README.md](docs/architecture/README.md). Decision records are indexed in [docs/architecture/adr](docs/architecture/adr/README.md); current risks are tracked in the [architecture risk register](docs/architecture/risk-register.md), and unresolved choices in [deferred decisions](docs/architecture/decisions.md).

## Responsible data handling

- Begin with synthetic data, public datasets, and explicitly authorised applications.
- Do not intercept third-party traffic or collect prompts and responses without permission.
- Minimise, redact, and restrict access to sensitive information.
- Keep API keys and other secrets out of source control and application logs.
- Respect dataset and model licences and provider data-use terms.
- Treat automated findings as indicators for investigation, not proof of truth, exploitability, or regulatory compliance.

## Development status

This repository is being established for research, dataset engineering, model experiments, and product implementation. No production readiness, detection accuracy, or security guarantee is claimed at this stage.


## Development setup

See [Contributor Guide](docs/CONTRIBUTING.md) for the supported setup and quality commands. Backend dependencies and tooling are configured in `backend/pyproject.toml`; frontend scripts and strict TypeScript checks are configured in `frontend/package.json`. Copy the root `.env.example` to `.env` for local-only settings. Never commit real credentials or customer trace data.

Quick checks from the repository root:

```bash
make docs-check
make install-backend
make backend-lint backend-format-check backend-typecheck backend-test
make frontend-install frontend-lint frontend-typecheck frontend-test frontend-build
```

## Research references

- [NIST AI Risk Management Framework: Generative AI Profile (NIST AI 600-1)](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [OWASP Top 10 for Large Language Model Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [LangSmith documentation](https://docs.smith.langchain.com/)
- [Hugging Face documentation](https://huggingface.co/docs)
- [DeepEval documentation](https://docs.confident-ai.com/)
- [Ragas documentation](https://docs.ragas.io/)
- [Microsoft Presidio documentation](https://microsoft.github.io/presidio/)
- [OpenTelemetry documentation](https://opentelemetry.io/docs/)

## License

This project is intended to use the MIT License. See [LICENSE](LICENSE) once the license file is added.
