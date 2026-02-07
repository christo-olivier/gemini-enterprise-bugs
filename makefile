-include .env

adk-web:
	uv run adk web

# Pattern rule for deploying agents
# Usage: make deploy-session_id_agent or make deploy-file_render_agent
deploy-%:
	$(eval AGENT_NAME := $*)
	$(eval DISPLAY_NAME := $(shell echo "$*" | sed 's/_/ /g' | awk '{for(i=1;i<=NF;i++)$$i=toupper(substr($$i,1,1))tolower(substr($$i,2))}1'))
	(uv export --no-hashes --no-header --no-dev --no-emit-project --no-annotate > $(AGENT_NAME)/.requirements.txt 2>/dev/null || \
	uv export --no-hashes --no-header --no-dev --no-emit-project > $(AGENT_NAME)/.requirements.txt) && \
	uv run adk deploy agent_engine \
		--project=$(PROJECT_ID) \
        --region=$(LOCATION_ID) \
		--requirements_file=$(AGENT_NAME)/.requirements.txt \
        --display_name="$(DISPLAY_NAME)" \
        $(AGENT_NAME) && \
	rm $(AGENT_NAME)/.requirements.txt

install:
	uv sync
