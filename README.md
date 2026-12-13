# Company Policy Assistant

The Company Policy Assistant is a Python-based tool designed to make it easier for employees to find and understand company policies.

Instead of having to go through lengthy documents to find specific information, employees can simply ask questions and get answers based on the available company policy documents.

The assistant searches through the documents to find relevant information and provides answers with references to the original sources, so employees can easily verify where the information came from.

It is also designed to avoid guessing. If a question cannot be answered using the available documents, the assistant will clearly let the user know rather than provide misleading information.

## Features

- Easy access to company policies: Employees can ask questions in simple language and get relevant answers.
- Document search: The assistant finds useful information from the available company policy documents.
- Source citations: Each answer includes references to the document it came from.
- Reliable answers: If the documents don't contain the information needed, the assistant says so instead of guessing.
- REST API: FastAPI is used to make the assistant accessible through an API endpoint.

## Installation

Follow these steps to get the project running on your computer.

### 1. Clone the repository

First, download the project from GitHub and move into its folder.

```bash
git clone https://github.com/Davies-star/company-policy-assistant.git
cd company-policy-assistant
```

### 2. Create a virtual environment

Create a virtual environment to keep the project's dependencies separate from other Python projects.

```bash
python -m venv venv
```

### 3. Activate the virtual environment

If you're using Windows PowerShell, run:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install the required packages

Once the virtual environment is activated, install the packages needed to run the project.

```bash
pip install -r requirements.txt
```

## Running the Application

Start the FastAPI server by running:

```bash
uvicorn app.main:app --reload
```

Once the server starts, open your browser and visit:

- API Documentation: http://127.0.0.1:8000/docs
- Health Check: http://127.0.0.1:8000/health

## Using the API

Send a POST request to:

`http://127.0.0.1:8000/ask`

Example request:

```json
{
  "question": "How many days of annual leave do employees receive?"
}
```

The assistant returns an answer along with citations from the relevant policy documents.

If the documents do not contain the requested information, the assistant will say so instead of guessing.

## Running Tests

To run the project tests, make sure your virtual environment is activated and execute:

```bash
python -m tests.test_document_processor
python -m tests.test_policy_pipeline
python -m tests.test_retrieval
python -m tests.test_answer_generator
python -m tests.test_api
```
Before running the API tests, make sure the FastAPI server is running in a separate terminal.

These tests check document processing, policy retrieval, answer generation, and API responses.