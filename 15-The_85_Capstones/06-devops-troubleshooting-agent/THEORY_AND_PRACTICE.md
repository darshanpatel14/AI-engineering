# Capstone 06: DevOps Troubleshooting Agent

## 1. High-Level Theory: AI in Operations
When a production server goes down at 3 AM, human Site Reliability Engineers (SREs) follow a standard "Runbook":
1. Check the server health metrics (CPU, RAM).
2. Pull the last 100 lines of application logs.
3. Search for "Exception" or "Error".
4. Cross-reference the error with recent GitHub commits.

A **DevOps Troubleshooting Agent** automates this exact runbook. By giving an LLM tools that can query Kubernetes (`kubectl`), AWS CloudWatch, or Datadog, the Agent can ingest the raw logs, identify the stack trace, and instantly summarize the root cause of the outage.

## 2. Industry Frameworks: Read-Only Tool Binding
In LangChain, we bind specific Python functions to the Agent. For DevOps, these functions wrap CLI commands (like `kubectl get pods`).

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Accidental Deletion (Write Privileges)**
> What happens if the Agent reads a log saying *"Pod out of memory"*, and decides the best way to fix it is to run `kubectl delete deployment my-database`?
> If the Agent has write-access to your production infrastructure, an LLM hallucination will cause a catastrophic, career-ending outage.
> **Production Fix:** A DevOps Troubleshooting Agent MUST operate on an IAM Role that has strictly **Read-Only** permissions (e.g., `AmazonEC2ReadOnlyAccess`). It should only be allowed to *read* logs and metrics, never alter state. 

> [!WARNING]
> **Context Window Flooding**
> Standard application logs contain millions of lines of debug noise. If the Agent blindly runs `fetch_logs("payment-service")`, the API will return 500,000 tokens of text, instantly crashing the LLM's context window.
> **Production Fix:** The logging tool must enforce strict limits. It should use `grep` internally to only return lines containing "ERROR", or strictly limit the output to the last 50 lines.

## 4. Practice Lab
The `production_devops_agent.py` file demonstrates a LangChain Agent equipped with read-only infrastructure tools. It is designed to safely parse server status and logs without risking system state.
