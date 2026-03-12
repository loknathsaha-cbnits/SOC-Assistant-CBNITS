import os

# Base directory
BASE = "src"

# Directories to create
dirs = [
    "src/app/agents",
    "src/app/graph/states",
    "src/app/memory",
    "src/app/tools",
    "src/baseline",
    "src/data/logs",
    "src/ingestion",
    "src/utils",
]

# Files to create with optional stub content
files = {
    # agents
    "src/app/agents/__init__.py": "",
    "src/app/agents/orchestrator.py": "# Orchestrator agent\n",
    "src/app/agents/log_ingestor.py": "# Agent 1 - Log Ingestor\n",
    "src/app/agents/triage.py": "# Agent 2 - Triage\n",
    "src/app/agents/threat_hunter.py": "# Agent 3 - Threat Hunter\n",
    "src/app/agents/investigator.py": "# Agent 4 - Investigator\n",
    "src/app/agents/escalation.py": "# Agent 5 - Escalation\n",
    "src/app/agents/reporter.py": "# Agent 6 - Reporter\n",

    # graph
    "src/app/graph/__init__.py": "",
    "src/app/graph/builder.py": "# LangGraph wiring\n",
    "src/app/graph/states/__init__.py": "",
    "src/app/graph/states/soc_state.py": "# Shared SOC state\n",

    # memory
    "src/app/memory/__init__.py": "",
    "src/app/memory/store.py": "# Agent memory / history store\n",

    # tools
    "src/app/tools/__init__.py": "",
    "src/app/tools/file_tools.py": "# read_log_file tool\n",
    "src/app/tools/intel_tools.py": "# AbuseIPDB, ThreatFox tools\n",
    "src/app/tools/analysis_tools.py": "# Correlate, severity analysis tools\n",
    "src/app/tools/report_tools.py": "# Save report tool\n",

    # baseline
    "src/baseline/__init__.py": "",
    "src/baseline/baseline.py": "# Normal behavior profiles\n",

    # data
    "src/data/logs/auth.log": "",

    # ingestion
    "src/ingestion/__init__.py": "",
    "src/ingestion/watcher.py": "# File watcher using watchdog\n",

    # utils
    "src/utils/__init__.py": "",
    "src/utils/llm.py": "# Groq LLM factory\n",
    "src/utils/broadcaster.py": "# WebSocket message sender\n",

    # root-level files
    "src/backend.py": "# FastAPI server\n",
    "src/dashboard.html": "<!-- Browser UI -->\n",
    "src/log_generator.py": "# Log simulator\n",
    "src/.env": "# API keys\n",
    "src/requirements.txt": "# Python dependencies\n",
}

def create_structure():
    # Create all directories
    for d in dirs:
        os.makedirs(d, exist_ok=True)
        print(f"  [DIR]  {d}/")

    # Create all files
    for filepath, content in files.items():
        with open(filepath, "w") as f:
            f.write(content)
        print(f"  [FILE] {filepath}")

    print(f"\nDone! Project structure created under '{BASE}/'")

if __name__ == "__main__":
    create_structure()