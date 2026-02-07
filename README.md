# ETHOS Rule Engine – Python

## System Context

ETHOS is a multi-repository system, where each component is independently deployable but designed to work together as a single ethical decision platform. This repository contains the ethical rule evaluation engine used by the ETHOS system.

## Related Repositories

- **ETHOS Backend** – Backend orchestration service for ethical prioritization, persistence, and analytics  
  🔗 https://github.com/gowtham-m-2005/ethos-backend

- **ETHOS Frontend** – User interface for package submission, monitoring, and analytics  
  🔗 https://github.com/gowtham-m-2005/ethos-frontend

## Role of This Repository in the System

This service acts as the ethical decision engine within the ETHOS system. It is responsible for evaluating package data and producing a transparent, explainable ethical assessment.

### Responsibilities include:

- Analyzing package descriptions and metadata
- Applying deterministic, rule-based ethical logic
- Assigning an ethical score and urgency level
- Classifying delivery domain (e.g., medical, food, essential, standard)
- Generating human-readable explanations for decisions

The rule engine is intentionally isolated from orchestration and persistence concerns.

## Ethical Evaluation Approach

The system uses a rule-based evaluation model rather than machine learning.

### Key characteristics:

- Deterministic and explainable decision-making
- Domain keyword detection within package descriptions
- Scoring based on ethical dimensions such as:
  - Potential harm
  - Human vulnerability
  - Time sensitivity

### Each evaluation produces:

- A numerical ethical score
- A priority indicator
- A textual explanation describing why the score was assigned

This design ensures transparency, auditability, and predictable behavior.

## System Interaction Flow

1. Backend sends package details to the rule engine over HTTP
2. Rule engine evaluates the request using predefined ethical rules
3. Ethical score, delivery classification, and explanation are returned
4. Backend persists results and recalculates system-wide priorities

The rule engine does not store data or manage state.

## API Behavior

- Exposes a lightweight HTTP interface for ethical evaluation
- Accepts structured package input
- Returns structured, explainable evaluation output
- Designed for low latency and stateless operation

## Tech Stack

- Python
- Lightweight HTTP framework
- Rule-based evaluation logic

## Design Principles

- **Explainability-first**: Every decision includes a human-readable explanation
- **Stateless operation**: No persistence or priority management
- **Loose coupling**: Can be replaced or extended without backend changes
- **Ethical transparency**: No black-box decision making

## Deployment Note

The rule engine is deployed as an independent service and communicates with the backend over HTTP. This separation allows ethical logic to evolve independently while maintaining system stability and architectural clarity.
