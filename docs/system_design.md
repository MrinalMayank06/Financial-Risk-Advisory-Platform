# System Design - Financial Risk & Advisory Platform

## Objective
This platform detects suspicious financial transactions, summarizes portfolio/risk KPIs, and answers regulatory or policy questions through a RAG assistant.

## Main layers
1. **FastAPI backend** exposes APIs for ingestion, prediction, document search, analytics and agent interaction.
2. **Data layer** stores raw domain records in MongoDB/Cosmos DB and CSV files for reproducible local demo.
3. **ML layer** cleans data, creates features, trains `RandomForestClassifier for fraud risk detection`, persists model as `artifacts/models/fraud_model.joblib`.
4. **GenAI layer** contains RAG + agents + MCP-style orchestrator.
5. **Azure layer** deploys API on App Service and optionally connects Azure OpenAI, Azure AI Search, Cosmos DB, Fabric/ADF.
6. **Analytics layer** exports curated tables to Power BI.

## Request lifecycle
User -> FastAPI route -> schema validation -> service/agent/model -> database/logging -> formatted response.

## Why this architecture
It separates API, ML, RAG, database and deployment concerns. This makes the project easy to explain in technical walkthrough and easy to extend later.
