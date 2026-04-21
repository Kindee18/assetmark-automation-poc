.PHONY: test audit help

help:
	@echo "AssetMark AWS Infrastructure Auditor"
	@echo ""
	@echo "Usage:"
	@echo "  make audit    Run the automated infra health check (simulation)"
	@echo "  make test     Run unit tests for the auditor logic"

audit:
	@echo "[START] Starting AWS Infrastructure Audit..."
	@python3 src/main.py

test:
	@echo "[SETUP] Running verification tests..."
	@python3 -m pytest tests/
