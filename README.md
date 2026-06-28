# Precision Agriculture: Autonomous Weed Cutting & Detection (Level 2)

This repository contains the containerized Level 2 architecture for autonomous weed detection and cutting using the **MH-Weed16** dataset, a **ResNet50 CNN** image classifier, and a **PPO Reinforcement Learning** cutting agent.

## System Architecture

The architecture consists of the following microservices running in Docker:

- **Weed Classifier** (`weed-classifier`): ResNet50 CNN using Transfer Learning (ImageNet pre-trained), augmented and fine-tuned for classifying 16 weed species from Maharashtra fields.
- **RL Agent** (`rl-agent`): Proximal Policy Optimization (PPO) agent trained using gymnasium environment to make optimal weed cutting decisions while minimizing crop damage.
- **Orchestrator** (`airflow`): Apache Airflow DAGs automating the retraining of the classifier and reinforcement learning agent with accuracy/safety validation gates.
- **Model Registry** (`mlflow-server`): Model tracking and validation runs logged under MLflow.
- **Gateway API** (`fastapi-gateway`): Fast API gateway route provider.
- **Dashboard** (`frontend`): React Web UI telemetry viewer showing real-time grid coordinates and weed cutting decisions.
- **Database** (`postgres`): Backend storage for Airflow, MLflow, and the application gateway.

## Getting Started

### Prerequisites

Make sure you have Docker and Docker Compose installed:

```bash
docker --version
docker-compose --version
```

### Running the Environment

Build and launch the containers:

```bash
docker-compose up --build
```

Access the UI dashboards:

- **FastAPI Gateway**: [http://localhost:8000](http://localhost:8000)
- **Airflow**: [http://localhost:8080](http://localhost:8080)
- **MLflow**: [http://localhost:5050](http://localhost:5050)
- **React Frontend Dashboard**: [http://localhost:3000](http://localhost:3000)
