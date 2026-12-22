# 🌙 NightWatch AI – Autonomous Multi-Agent Code Maintenance System

## 🚀 Project Overview

NightWatch AI is an autonomous multi-agent software development system designed for the Night Shift Hackathon. It uses multiple AI-agent roles to automate code maintenance, testing, and quality monitoring.

The goal is to reduce repetitive development work and create a workflow where agents can independently perform tasks, identify issues, and report their results.

## 🎯 Problem Statement

Software developers spend significant time fixing bugs, running tests, reviewing code, and monitoring code quality. These repetitive activities can slow down development.

NightWatch AI aims to automate these activities through a coordinated multi-agent workflow.

## 🤖 AI Agents

### 1. Planner Agent
- Identifies pending development tasks.
- Selects tasks from the task list.
- Tracks completed tasks.

### 2. Developer Agent
- Implements assigned code changes.
- Improves existing code.
- Applies task-specific modifications.

### 3. Testing Agent
- Automatically executes Python unit tests.
- Identifies test failures.
- Reports test execution results.

### 4. Quality Agent
- Supports SonarScanner execution when configured.
- Checks code quality.
- Reports detected issues and scan status.

### 5. Orchestrator Agent
- Coordinates the agent workflow.
- Transfers task information between agents.
- Records execution logs.
- Saves checkpoints and task status.

## 🔄 How It Works

1. The Planner Agent selects a pending task.
2. The Developer Agent implements the required changes.
3. The Testing Agent executes automated tests.
4. The Quality Agent checks the code.
5. The Orchestrator records results and updates task status.
6. Execution events are saved with timestamps.

## 🛠️ Technologies Used

- Python
- Pytest
- Git and GitHub
- SonarQube Cloud
- GitHub Actions
- Multi-Agent Architecture
- JSON-based task management

AI tools: Add Tirion, Omega, and any other AI tools here only after actually using them.

## 📂 Project Structure

text
NightWatch-AI/
│
├── nightwatch/
│   ├── agents/
│   │   ├── planner.py
│   │   ├── developer.py
│   │   ├── tester.py
│   │   └── quality.py
│   │
│   ├── integrations.py
│   ├── orchestrator.py
│   ├── sample_utils.py
│   └── __main__.py
│
├── tests/
│   └── test_sample_utils.py
│
├── runs/
│   └── README.md
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── tasks.json
├── sonar-project.properties
├── requirements.txt
└── README.md


## ⚙️ Installation and Setup

### Prerequisites
- Python 3.10 or higher
- Git
- Visual Studio Code (recommended)

### Step 1: Clone the Repository

bash
git clone https://github.com/YOUR_USERNAME/NightWatch-AI.git
cd NightWatch-AI


### Step 2: Create a Virtual Environment

bash
python -m venv .venv


Activate it:

Windows:
bash
.venv\Scripts\activate


Linux/macOS:
bash
source .venv/bin/activate


### Step 3: Install Dependencies

bash
pip install -r requirements.txt


### Step 4: Run the Project

bash
python -m nightwatch


Run multiple cycles:

bash
python -m nightwatch --cycles 3


### Step 5: Run Tests

bash
python -m pytest -q

## 📊 SonarQube Integration

NightWatch AI includes a GitHub Actions workflow for SonarQube Cloud scanning.

The workflow:
- Runs automated tests.
- Scans the project.
- Sends analysis to SonarQube Cloud.
- Allows code quality to be monitored.

Configure the following GitHub repository settings:

- SONAR_TOKEN – GitHub Actions secret.
- SONAR_ORGANIZATION – Repository variable.
- SONAR_PROJECT_KEY – Repository variable.

The main branch quality gate must be checked separately in SonarQube Cloud.

## 🔌 Tirion and Omega Integration

The project includes an integration module reserved for connecting Tirion and Omega using their official APIs or SDKs.

These integrations require the appropriate documentation, credentials, and configuration. They should only be described as operational after successful implementation and testing.

## 📝 Execution Logs

The project records execution events in:

text
runs/nightwatch.jsonl

The logs include:
- Task selection
- Developer results
- Testing results
- Quality-check results
- Task completion
- Execution timestamps

For hackathon evidence, run the system for at least six continuous hours and preserve the genuine generated logs.

## 🔮 Future Improvements

- Full Tirion and Omega integration.
- Improved automatic error correction.
- Persistent recovery from interrupted tasks.
- Advanced agent-to-agent communication.
- Automated pull request reviews.
- Quality-gate enforcement before merging.
- Detailed monitoring dashboard.

## 🏁 Conclusion

NightWatch AI demonstrates a multi-agent approach to automating software maintenance and code quality checks. By coordinating planning, development, testing, and quality monitoring, the project aims to make software development workflows more efficient and reliable.

Built for the Night Shift Hackathon.
