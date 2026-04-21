# AssetMark AWS Infrastructure Auditor

This Proof of Concept (PoC) demonstrates an **Automation-First** approach to managing production AWS environments, specifically tailored for AssetMark's focus on stability and compliance.

## 🏛️ Architecture
- **Logic:** Python-based auditing engine for AWS resource states.
- **Goal:** Automate the detection of configuration drift and security violations in CloudFormation-managed stacks.

## 🚀 Usage
- Run `make audit` to simulate a production infrastructure health check.
- Run `make test` to verify the logic.
