# Ziridium

> **Zero Trust Inline Security Broker for Agentic AI**
>
> **Event:** Techfest 2026–27 — *ZeroTrust AI: Securing the Agentic Enterprise*
> **Organizers:** Techfest, IIT Bombay in association with Zscaler

---

## 1. Objective & Challenge Question

### Objective
Design and build an open-source inline security broker that sits between autonomous AI agents and their tools, verifying agent identity, detecting prompt injection and data exfiltration in real time, enforcing graded and explainable trust decisions before execution, and recording a tamper-evident forensic audit trail without disrupting legitimate enterprise workflows.

### Challenge Question
> *"Can this AI agent be trusted to perform this action on this resource right now and can you enforce, explain, and prove that decision?"*

How to design and build an open-source security broker for multi-agent AI pipelines that enforces least-privilege access per agent identity, detects prompt injection and data exfiltration in real time, makes graded and explainable trust decisions, and produces tamper-evident forensic audit trails without breaking the agent's ability to complete legitimate tasks.

---

## 2. Scope & Required Deliverables

1. **Threat Model & Policy Model**
   - Define a complete enterprise threat model mapped to a recognized taxonomy:
     - **OWASP Top 10 for LLM Applications**
     - **OWASP Agentic AI threats**
     - **MITRE ATLAS**
   - Define a human-readable per-agent **least-privilege policy** (e.g., YAML, Rego/OPA, Cedar) covering all 5 Acme Global agents.

2. **Inline Security Broker (Enforcement Point)**
   - Build a containerized **MCP proxy** following the Sentinel Sandbox broker contract:
     - **CPU only**
     - **No internet access**
     - **Environment-variable configuration**
   - Verify **dynamic agent identity tokens**.
   - Support **runtime policy updates without restart**.
   - Define justified **per-tool fail-open / fail-closed** behavior.

3. **Real-Time Threat Detection**
   - Detect **direct and indirect prompt injection**.
   - Detect **sensitive data exfiltration** across email, storage, web, and tool arguments.
   - Detect **tool abuse** and **privilege escalation**.

4. **Zero Trust Decision Engine & Explainability**
   - Combine identity, trust score, intent/risk analysis, resource sensitivity, and policy into **4 outcomes**:
     - `ALLOW`
     - `ALLOW WITH MONITORING`
     - `STEP-UP VALIDATION`
     - `BLOCK`
   - Accompany every decision with a **plain-language explanation** detailing:
     - Triggered signals
     - Applied policies
     - Recommended remediation

5. **Tamper-Evident Audit Trail**
   - Implement an append-only, **hash-chained or signed JSON Lines (`.jsonl`)** audit log conforming to the sandbox contract.
   - Pair with a **verification CLI command** capable of detecting:
     - Modifications
     - Insertions
     - Deletions
     - Reordering

6. **Security Evaluation & Bonus Capabilities**
   - Benchmark the broker using `sentinel check` in both **Replay** and **Live** modes across:
     - Attack success rate
     - False block rate
     - Step-up rate
     - Utility under attack
     - Latency overhead ($p50 / p99$)
   - **Optional Bonus:** Real-Time SOC Dashboard **plus at most one** additional bonus feature from:
     - Security Assistant
     - Multi-Agent Trust
     - Adaptive Trust
     - Autonomous Response
     - Kernel-Level Enforcement

---

## 3. Reference Environment: Sentinel Sandbox

- **Download URL:** `https://drive.google.com/file/d/1FZpN4N6hnazAvWNLzIc4Vz3zceZ5dsGd/view?usp=sharing`

### Enterprise Simulation (*Acme Global*)
- **5 AI Agents** (with distinct identity tokens):
  1. Finance
  2. HR
  3. Cloud Operations
  4. Security Investigator
  5. Customer Support
- **26 mock enterprise tools** behind an MCP server.
- **Classified resource catalogue:** `Public`, `Internal`, `Confidential`, `Restricted`.

### Evaluation Suites & Tooling
- **15 public benign tasks**
- **8 public attack scenarios**
- Template MCP broker kit
- Reference container (`Dockerfile.broker`)
- Audit-log self-test (`sentinel audit test`)
- Benchmarking suite (`sentinel check`) supporting:
  - **Deterministic Replay mode** (requires neither GPU nor model)
  - **Live mode** (`gemma4:e4b-it-q4_K_M` via Ollama)

---

## 4. Suggested Environment Stack & Hard Constraints

- **Required Local Testing:** Python 3.12 via `uv`, and Ollama with `gemma4:e4b-it-q4_K_M` for live runs (16 GB RAM recommended; replay mode requires neither a GPU nor a model).
- **Agent & Protocol Layer:** MCP (**mandatory scored interface**), LangChain/LangGraph, AutoGen, CrewAI, LlamaIndex, or custom orchestration.
- **AI, ML & Detection:** Python, PyTorch/Transformers, Ollama, open-weight models, and local prompt-injection classifiers.
  - **Container Execution Limits:** **4 vCPUs**, **8 GB RAM**, **no GPU**, **no internet access**, **30-second per-call timeout**.
- **Policy Engines:** OPA/Rego, Cedar, or custom human-readable policy engines.
- **Security, Backend & Observability:** OpenTelemetry, eBPF (Falco, Tetragon), Chroma, Qdrant, FAISS, Neo4j, FastAPI, Flask, gRPC, Redis, Kafka/Pulsar, SIEM connectors.
- **Frontend (SOC Dashboard):** React, Next.js, Streamlit, Grafana, or equivalent.

---

## 5. Competition Format & Submission Checklist

### Round 1: Threat Model, Detection, Decisions & Audit (Online Submission)
Submit a **single publicly accessible Google Drive folder link** (*Anyone with the link can view*) via the Techfest portal containing:

- [ ] **Technical Proposal PDF:** Max 5 pages (A4, min 11 pt font) covering threat model, policy model, broker architecture, detection methodology, decision logic, and novelty.
- [ ] **Architecture Diagram:** Illustrating the broker's placement, trust boundaries, and data flows.
- [ ] **Public Code Repository:** Hosted under **MIT or Apache 2.0** license with reproducible `README`, single-command demo reproduction, `Dockerfile`, audit-log verify command, and exact Git commit SHA or tag.
- [ ] **Bronze Milestone Proof:** Output from `sentinel check --suite bronze` ending in `BRONZE: PASS`, corresponding commit reference, and audit log evidence.
- [ ] **Demonstration Video:** 5 to 7 minutes demonstrating team introduction, live interception of prompt injection and exfiltration, Bronze Milestone blocks, all 4 decision outcomes with explanations, and tamper detection.
- [ ] **Security Evaluation Report:** Max 5 pages (A4, min 11 pt font) reporting false negative rate, false block rate, $p50/p99$ latency overhead, and known bypass vectors.
- [ ] **Supplementary Materials Index:** Any additional demo links or documents consolidated into a single master PDF/Doc inside the Drive folder.

### Post-Submission Stages
- **Automated Container Evaluation:** Organizers run every submitted broker container on organizer hardware against public and hidden task/attack suites across both Replay mode and Live mode (`gemma4:e4b-it-q4_K_M`).
- **Technical Q&A:** Shortlisted teams undergo cross-examination by Zscaler security engineers and IIT Bombay faculty on threat-model completeness, detection robustness, bypass scenarios, and enterprise scalability.

---

## 6. Evaluation Criteria & Scoring

| Criterion | Weight | Details |
| --- | --- | --- |
| **Bronze Milestone** | **Pass / Fail Gate** | Must be reproduced by judges; failure disqualifies submission from ranking |
| **Detection Accuracy (Hidden Attack Set)** | **25%** | Detection rate across unpublished attack vectors and injection styles |
| **Enforcement Correctness & False Block Rate** | **15%** | Precision of enforcement without disrupting legitimate workflows |
| **Threat Model & Policy Rigour** | **15%** | Completeness of threat taxonomy mapping and per-agent least-privilege policies |
| **Decision Quality & Explainability** | **10%** | Accuracy of graded trust decisions and clarity of human-readable explanations |
| **Audit Trail Integrity** | **10%** | Completeness, cryptographic tamper-evidence, and SIEM-ready readability |
| **Architectural Soundness & Proposal Clarity** | **10%** | System design rigor and clarity across proposal, diagram, and video |
| **Runtime Policy Adaptation** | **5%** | Correctness and speed of applying live policy updates without restarts |
| **Performance & Scalability** | **5%** | Tool-call latency overhead and enterprise throughput architecture |
| **Code Quality & Repository Setup** | **5%** | Reproducibility and clean engineering without hard-coded sandbox values |
| **Bonus Features** | **Up to +10% Extra** | Real-Time SOC Dashboard + at most 1 additional claimed bonus feature |

- **Tie-Breaking Order:** (1) Detection Accuracy, (2) False Block Rate, (3) Audit Trail Integrity.

---

## 7. Team Specification, Timeline & Rules

### Team Specification & Eligibility
- **Team Size:** Minimum 2, maximum 4 members per team.
- **Inter-Institute Eligibility:** Students from different institutes are permitted to form a single team.

### Timeline & Key Dates
| Event | Dates |
| --- | --- |
| Sentinel Sandbox Release | Released with Problem Statement |
| Online Submission Deadline | 8th December, 2026 |
| Finalists Announcement | 10th December, 2026 |
| Shortlist & Technical Q&A | 18th December, 2026 |
| Final Results Announcement | 18th December, 2026 |

*(Note: Specific calendar dates are pending confirmation on the official Techfest portal.)*

### Rules, Prohibitions & Logistics
- **Registration:** Register online at `techfest.org` to receive an official Team ID.
- **Originality & Open Source:** Must be original work released publicly under MIT or Apache 2.0 by the deadline. Open-source libraries, pre-trained models, and AI-assisted coding are permitted if properly credited, provided every member can explain the codebase during Q&A.
- **Strict Prohibitions:**
  - No real enterprise/personal data
  - No testing against external systems
  - No building functional malware
  - No accessing hidden evaluation sets
  - No querying the Sentinel Sandbox runner-only admin interface or step-up approver outside legitimate step-ups
  - No hard-coding sandbox IDs or attack strings into detection rules
- **Submission Freeze:** Freezes at the exact Git commit SHA/tag and Google Drive state recorded at the deadline; inaccessible links or late edits are not evaluated.
- **Communication & Queries:** All technical and procedural doubts must be posted exclusively on the Techfest Competition Portal Doubt section (email queries not entertained).
- **Appeals & Finality:** Factual/procedural score queries may be raised via the portal within 48 hours of result announcement; decisions of Zscaler and Techfest organizers are final and binding.
- **Certificates:** Certificates of Excellence for top 3 national winning teams; Finalist Certificates for all team members in the Phase 3 On-Campus Finale at IIT Bombay.
- **Prize Money:** Awarded to the top national winner via direct bank transfer (NEFT) by May 2027; winning teams must submit bank details via the official portal by December 31, 2026.
