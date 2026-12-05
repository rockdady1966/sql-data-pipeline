# Personal Financial Intelligence Platform

## Project Objective

Design and develop a secure, enterprise-quality, AI-powered personal financial intelligence platform using Python and Visual Studio Code Dev Containers.

The platform will operate entirely within a home network and provide:

- Financial transaction management
- Budget tracking
- Bill management
- Historical analytics
- Document management
- OCR processing
- AI-powered search
- AI financial assistant
- Reporting dashboards
- Long-term financial intelligence

The platform must prioritize:

- Security
- Privacy
- Local AI processing
- Scalability
- Maintainability
- Extensibility
- Production-grade architecture

---

# Core Technology Standards

## Primary Programming Language

Use Python as the standard language for all backend components.

### Python Usage

Python must be used for:

- APIs
- ETL Processes
- Analytics
- OCR Services
- AI Services
- Search Services
- Background Processing
- Financial Intelligence
- Scheduled Jobs

### Version

```text
Python 3.12+
```

---

## Frontend Technology

```text
React
TypeScript
Material UI
Chart.js
Plotly
```

---

## Database Technology

Use:

```text
Microsoft SQL Server
```

The MSSQL instance will run on a separate computer within my home network.

Requirements:

- Secure SQL Authentication
- TLS Encryption
- Dedicated Service Accounts
- Connection Pooling
- Configurable Connection Strings

---

# Solution Architecture

The solution must utilize Docker Compose and consist of the following services.

## Container 1 - React Dashboard

### Purpose

- User Interface
- Financial Dashboards
- Reports
- Search Interface
- Budget Management
- Bill Tracking
- Document Management
- AI Chat Interface

### Technology

```text
React
TypeScript
Material UI
Plotly
Chart.js
```

---

## Container 2 - FastAPI Backend

### Purpose

- Authentication
- Authorization
- Business Logic
- Financial Analytics
- Budget Processing
- Reporting APIs
- Data Ingestion
- Transaction Processing

### Technology

```text
Python
FastAPI
SQLAlchemy
Alembic
Pydantic
PyODBC
```

---

## Container 3 - OCR Processing Worker

### Purpose

- OCR Processing
- Receipt Extraction
- Statement Processing
- Metadata Extraction
- Document Text Extraction

### Technology

```text
Python
Tesseract
OpenCV
PyMuPDF
```

Requirements:

- Asynchronous Processing
- Queue-Based Architecture
- Retry Mechanisms
- Error Tracking

---

## Container 4 - AI Search & Assistant

### Purpose

- Semantic Search
- Retrieval Augmented Generation (RAG)
- Financial Assistant
- Financial Summaries
- Spending Analysis
- Trend Analysis
- Budget Recommendations

### Technology

```text
Python
LangChain
Ollama
SentenceTransformers
ChromaDB
```

---

## Container 5 - Scheduler Worker

### Purpose

- OCR Queue Processing
- Backup Jobs
- Report Generation
- Forecast Calculations
- Budget Analysis
- Data Validation
- Vector Index Updates
- Maintenance Tasks

### Technology

```text
Python
APScheduler
Celery
Redis (Optional)
```

---

# Infrastructure Diagram

```text
┌─────────────────────────────┐
│ React Dashboard             │
│ Container                   │
└─────────────┬───────────────┘
              │ HTTPS
              ▼

┌─────────────────────────────┐
│ FastAPI Backend             │
│ Container                   │
└───────┬───────────┬─────────┘
        │           │
        │           │
        ▼           ▼

┌────────────────┐ ┌─────────────────┐
│ MSSQL Server   │ │ Data Lake        │
│ Home Network   │ │ Document Store   │
└────────────────┘ └────────┬────────┘
                             │
                             ▼

                    ┌────────────────┐
                    │ OCR Worker     │
                    └──────┬─────────┘
                           │
                           ▼

                    ┌────────────────┐
                    │ AI/RAG Service │
                    │ Ollama         │
                    └────────────────┘

                           ▲
                           │

                    ┌────────────────┐
                    │ Scheduler      │
                    │ Worker         │
                    └────────────────┘
```

---

# Data Lake Requirements

Create a secure local data lake.

## Storage Structure

```text
DataLake/

├── Banking/
│   ├── Chase/
│   ├── Discover/
│   ├── CapitalOne/
│   └── FutureBanks/
│
├── Mortgage/
├── Utilities/
├── Insurance/
├── Taxes/
├── Investments/
├── Receipts/
├── Statements/
└── OCR/
```

### Storage Requirements

Store originals permanently.

Support:

- Immutable Documents
- Version Tracking
- Metadata Tracking
- Audit History
- Backup Support
- Restore Procedures

---

# Transaction Import Requirements

Initially support:

```text
Chase CSV Exports
```

Future-proof architecture for:

```text
Discover
Capital One
American Express
Credit Unions
Brokerages
Retirement Accounts
Investment Platforms
```

### Import Features

Support:

- Duplicate Detection
- Validation Rules
- Reprocessing
- Import History
- Audit Logging
- Error Reporting

---

# Financial Database Requirements

## Accounts

```text
AccountId
Institution
AccountName
AccountType
AccountNumberMasked
```

## Transactions

```text
TransactionId
AccountId
TransactionDate
Description
Amount
CategoryId
Merchant
SourceFile
CreatedDate
```

## Categories

```text
Entertainment
Mortgage
Utilities
Groceries
Dining
Travel
Insurance
Healthcare
Shopping
Savings
Investments
Transportation
Custom Categories
```

## Bills

```text
BillId
BillName
Amount
DueDate
Frequency
Category
LastPaidDate
```

## Budgets

```text
BudgetId
Category
BudgetAmount
Month
Year
```

## Historical Snapshots

```text
SnapshotDate
NetWorth
CashPosition
SavingsRate
TotalAssets
TotalLiabilities
MonthlySpend
```

---

# Document OCR Requirements

Supported Formats:

```text
PDF
JPG
JPEG
PNG
TIFF
```

Supported Documents:

- Bank Statements
- Credit Card Statements
- Mortgage Statements
- Utility Bills
- Tax Documents
- Insurance Documents
- Investment Statements
- Receipts

## OCR Workflow

```text
Upload
→ Save Original
→ Queue OCR Job
→ Extract Text
→ Extract Metadata
→ Save Results
→ Generate Embeddings
→ Index Content
```

---

# Document Indexing

Store metadata:

```text
DocumentId
FileName
DocumentType
Institution
Account
DocumentDate
UploadDate
Category
Tags
ExtractedText
OCRStatus
```

### Search Filters

Support:

- Date Range
- Institution
- Document Type
- Category
- Account
- Amount
- Tag Search
- Full Text Search

---

# Local AI Requirements

## AI Platform

The system must leverage an existing locally installed Ollama environment.

All financial data should remain inside the home network.

No cloud AI dependencies should be required.

### Supported LLMs

```text
llama3
mistral
phi3
deepseek-r1
qwen3
```

### Embedding Models

```text
nomic-embed-text
mxbai-embed-large
bge-large
bge-small
```

Embeddings must be generated locally.

---

# Semantic Search Requirements

Support questions such as:

```text
How much did I spend on restaurants last year?

Show all Netflix transactions since 2024.

Find all mortgage payments over $2,000.

Show tax documents from 2025.

What was my average electric bill for the last 12 months?

Show all receipts related to home improvement.
```

---

# Retrieval Augmented Generation (RAG)

Implement full RAG architecture.

### Workflow

```text
User Question
→ Retrieve Documents
→ Retrieve Transactions
→ Retrieve Bills
→ Retrieve Budget Data
→ Build Context
→ Query Ollama
→ Generate Response
→ Include Citations
```

### Requirements

- Source Citations
- Confidence Scores
- Referenced Documents
- Referenced Transactions

---

# Financial Intelligence Engine

The AI layer must automatically identify:

## Recurring Bills

```text
Mortgage
Electric
Gas
Internet
Phone
Insurance
Netflix
Spotify
Disney+
Amazon Prime
```

## Subscription Detection

Track:

```text
Name
Cost
Frequency
Annual Cost
Trend
```

## Trend Detection

Detect:

- Spending Growth
- Spending Decline
- Category Changes
- Budget Breaches
- Unusual Activity

## Budget Analysis

Examples:

```text
Entertainment spending increased 11%.

Dining exceeded budget by 7%.

Savings rate improved by 5%.

Utility costs increased by 15% year-over-year.
```

---

# Dashboard Requirements

## Executive Dashboard

Display:

- Net Worth
- Cash Position
- Monthly Income
- Monthly Expenses
- Savings Rate
- Upcoming Bills

## Spending Dashboard

Display:

- Category Breakdowns
- Entertainment Percentage
- Spending Trends
- Monthly Comparisons
- Annual Comparisons

## Bills Dashboard

Display:

- Recurring Bills
- Upcoming Bills
- Overdue Bills
- Bill History

## Document Dashboard

Display:

- Uploaded Files
- OCR Results
- Search Results
- Linked Transactions
- Linked Bills

## AI Dashboard

Provide:

- Financial Assistant Chat Interface
- Spending Insights
- Financial Summary Generation
- Natural Language Queries

---

# Security Requirements

This platform contains highly sensitive personal financial data.

## Authentication

Implement:

```text
Argon2 Password Hashing
JWT Authentication
Refresh Tokens
MFA-Ready Design
```

## Authorization

```text
Role-Based Access Control (RBAC)
```

## Secrets Management

Store:

```text
Database Credentials
API Keys
Encryption Keys
JWT Secrets
```

Using:

```text
Docker Secrets
Environment Variables
```

Never hard-code secrets.

## Database Security

Implement:

- TLS Encryption
- Least Privilege
- Dedicated Service Accounts
- Connection Encryption

## Logging

Never log:

- Passwords
- Account Numbers
- SSNs
- Access Tokens

Implement:

- Security Logs
- Audit Logs
- Application Logs

## Network Security

Implement:

- Home Network Only Access
- Firewall Restrictions
- TLS Everywhere
- Approved IP Lists

---

# VS Code Development Requirements

Provide:

```text
VS Code Dev Containers
Docker Compose
Integrated Debugging
Pytest
Black
Ruff
Pre-Commit Hooks
GitHub Actions
```

---

# Testing Requirements

## Backend

```text
Pytest
Unit Tests
Integration Tests
API Tests
```

## Frontend

```text
Jest
React Testing Library
```

---

# Future Integrations

Design all services with API-first principles to support future integrations with:

- Plaid
- Fidelity
- Vanguard
- Charles Schwab
- TreasuryDirect
- Mortgage Providers
- Utility Providers
- Tax Software
- Microsoft Power BI

All integrations should be optional and disabled by default.

---

# Phase 1 Deliverables

Generate:

1. Complete Repository Structure
2. Docker Compose Configuration
3. VS Code Dev Container Configuration
4. FastAPI Backend
5. React Frontend
6. MSSQL Schema
7. SQLAlchemy Models
8. Alembic Migrations
9. OCR Worker
10. AI Search Service
11. Scheduler Service
12. Security Architecture
13. Test Framework
14. CI/CD Pipeline
15. Home Network Deployment Guide
16. Backup & Recovery Guide
17. RAG Architecture Documentation

---

# Design Goals

The final solution must be:

- Secure by Default
- Privacy Focused
- Local AI First
- Fully Containerized
- Enterprise Grade
- Modular
- Extensible
- Maintainable
- Production Ready
- Home Network Friendly
- Cloud Optional
- AI Ready
- Capable of Managing Decades of Financial History

---

# Final Instructions

Generate:

- Production-quality code
- Production-quality architecture
- Complete folder structure
- Detailed implementation roadmap
- Docker configurations
- Database schema
- Security controls
- CI/CD pipelines
- Deployment guidance
- Future enhancement recommendations

Assume this system will be used as a long-term personal financial intelligence platform and must be designed with the same rigor as a small enterprise financial application.