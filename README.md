# gcp-mlops-secure-pipeline

Secure-by-design MLOps pipeline on **Google Cloud** with Vertex AI, Cloud Storage, BigQuery, Artifact Registry and GitHub Actions (OIDC) — featuring governance, lineage and basic adversarial safeguards.

## Overview

* Data ➜ Train ➜ Evaluate ➜ Register ➜ Deploy ➜ Monitor
* Least-privilege IAM with Workload Identity Federation (no long-lived keys)
* Secret Manager for secrets, private Artifact Registry for images
* Structured logging + audit sinks (SOC-friendly)
* Vertex AI Model Monitoring (skew/drift)

## Architecture

```mermaid
flowchart LR
  subgraph GitHub
    A1[Commit/PR]
    A2[GitHub Actions OIDC to GCP]
  end

  subgraph GCP[Google Cloud Project]
    B1[Artifact Registry Docker]
    B2[Cloud Storage raw/curated]
    B3[BigQuery features/metrics]
    B4[Vertex AI Training Jobs]
    B5[Vertex AI Model Registry]
    B6[Vertex AI Endpoints]
    B7[Secret Manager]
    B8[Cloud Logging]
  end

  A2 -->|Build & Push| B1
  A2 -->|Launch Training| B4
  B2 --> B4
  B4 -->|Model & Metrics| B5
  B5 -->|Deploy| B6
  B6 -->|Prediction Logs| B8
  B4 -->|Metadata| B8
```

## Quickstart

1. Enable APIs: Vertex AI, Artifact Registry, Cloud Storage, BigQuery, Secret Manager.
2. Configure GitHub OIDC → GCP Workload Identity Federation.
3. Create Artifact Registry repo and GCS buckets as in `scripts/one_time_setup.sh`.
4. Commit & push to `main` → CI builds trainer image and launches Vertex training.

## Hardening next steps

* Enforce CMEK and VPC-SC for boundary control.
* Image signing with Cosign and Binary Authorization-style checks.
* Red-teaming (adversarial tests), PII detection on inputs.
