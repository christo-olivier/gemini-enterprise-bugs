# Gemini Enterprise Bugs

This repository contains AI Agents built with [Google's ADK (Agent Development Kit) framework](https://github.com/google/aidx) that demonstrate and test bugs present when agents are deployed to Google Agent Engine and served to users via Gemini Enterprise.

## Overview

The agents in this repository are designed to expose bugs that are present in Gemini Enterprise when these agents are deployed to Google Agent Engine and served to users. They serve as test cases and demonstrations of issues in Gemini Enterprise.

## Repository Structure

- **`file_render_agent/`** - Agent for rendering files to the user in the UI
- **`session_id_agent/`** - Agent for investigating sessions and session_ids
- **`user_docs_agent/`** - Agent for investigating how user uploaded documents are made available to the agent

## Getting Started

### Prerequisites

- Python 3.x
- Google ADK framework

### Installation

```bash
make install
```

### Local Testing

To test agents locally during development, use the ADK web interface:

```bash
make adk-web
```

This will start a local web server that provides an interactive interface where you can test your agents without deploying them to Agent Engine. The ADK web interface simulates agent interactions and helps you debug issues before deployment.

### Deploying Agents to Agent Engine

To deploy an agent to Google Agent Engine, use the `make deploy-<agent_name>` command. First, ensure you have set the required environment variables:

```bash
export PROJECT_ID=your-google-cloud-project-id
export LOCATION_ID=us-central1  # or your desired region
```

Then deploy an agent using:

```bash
make deploy-file_render_agent
make deploy-session_id_agent
make deploy-user_docs_agent
```

The deploy command will:
1. Export the project dependencies to a requirements file
1. Deploy the agent to Google Agent Engine with an appropriate display name
1. Remove local files that have been generated for deployment

## License

See [LICENSE](LICENSE) for details.
