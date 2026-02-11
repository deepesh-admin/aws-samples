# Medical Agent

A healthcare assistant agent built with the [Strands Agents SDK](https://strandsagents.com/) framework. This agent specializes in medical terminology and provides accurate, educational information about healthcare topics.

## Overview

The Medical Agent is designed to:
- Answer healthcare-related questions accurately
- Respond using proper medical terminology
- Provide clear explanations of medical concepts
- Educate users about medical terms, procedures, and conditions

**Note:** This agent provides educational information only and is not intended to replace professional medical advice.

## Prerequisites

- Python 3.10 or higher
- AWS credentials configured with access to Amazon Bedrock
- Amazon Bedrock model access enabled (default: Claude 4 Sonnet)

## Project Structure

```
medical-agent/
├── main.py                    # Main entry point
├── requirements.txt           # Python dependencies
├── README.md                  # This file
└── medical_agent/
    ├── __init__.py            # Package initialization
    └── agent.py               # Agent configuration and system prompt
```

## Installation

1. **Clone the repository** (if not already done):
   ```bash
   git clone <repository-url>
   cd medical-agent
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure AWS credentials**:
   Ensure your AWS credentials are configured with access to Amazon Bedrock:
   ```bash
   aws configure
   ```
   Or set environment variables:
   ```bash
   export AWS_ACCESS_KEY_ID=<your-access-key>
   export AWS_SECRET_ACCESS_KEY=<your-secret-key>
   export AWS_DEFAULT_REGION=us-west-2
   ```

## Usage

### Interactive Mode

Run the agent in interactive command-line mode:

```bash
python main.py
```

Example session:
```
============================================================
Medical Agent - Healthcare Information Assistant
============================================================

This agent provides educational information about medical
terminology and healthcare topics.

Type 'quit' or 'exit' to end the session.
Type 'help' for usage information.
------------------------------------------------------------

You: What is hypertension?

Agent: Hypertension, commonly known as high blood pressure, is a chronic medical 
condition characterized by persistently elevated arterial blood pressure...

You: quit

Thank you for using the Medical Agent. Goodbye!
```

### Programmatic Usage

You can also use the medical agent programmatically in your Python code:

```python
from medical_agent import create_medical_agent

# Create the agent
agent = create_medical_agent()

# Ask a question
response = agent("What is the difference between type 1 and type 2 diabetes?")
print(response)
```

## Example Questions

Here are some example questions you can ask the Medical Agent:

- "What is hypertension and what causes it?"
- "Explain the difference between MRI and CT scan"
- "What does CBC stand for in blood tests?"
- "Describe the symptoms of diabetes"
- "What is the function of the pancreas?"
- "Explain medical terminology: What does 'tachycardia' mean?"
- "What are the common side effects of antibiotics?"
- "What is the difference between acute and chronic conditions?"

## Agent Capabilities

The Medical Agent is configured to:

1. **Explain Medical Terminology**
   - Define medical terms with proper clinical vocabulary
   - Break down word origins (Latin/Greek roots)
   - Clarify healthcare abbreviations

2. **Provide Healthcare Information**
   - Describe common medical conditions
   - Explain diagnostic procedures
   - Discuss treatment approaches
   - Cover preventive healthcare topics

3. **Communicate Clearly**
   - Use proper terminology with lay explanations
   - Break down complex concepts
   - Provide relevant context

## Customization

### Modifying the System Prompt

To customize the agent's behavior, modify the `MEDICAL_SYSTEM_PROMPT` in `medical_agent/agent.py`:

```python
from strands import Agent

MEDICAL_SYSTEM_PROMPT = """Your custom system prompt here..."""

def create_medical_agent() -> Agent:
    agent = Agent(
        system_prompt=MEDICAL_SYSTEM_PROMPT
    )
    return agent
```

### Using a Different Model Provider

The Strands Agents SDK supports multiple model providers. To use a different provider:

```python
from strands import Agent
from strands.models import BedrockModel  # or other providers

model = BedrockModel(
    model_id="anthropic.claude-3-sonnet-20240229-v1:0",
    region_name="us-west-2"
)

agent = Agent(
    system_prompt=MEDICAL_SYSTEM_PROMPT,
    model=model
)
```

## Important Disclaimers

- This agent provides **educational information only**, not medical advice
- Always consult qualified healthcare professionals for personal medical concerns
- The agent does not diagnose conditions or recommend specific treatments
- Medical information should complement, not replace, professional consultation
- Seek emergency medical care for urgent symptoms

## License

See the LICENSE file in the root of this repository for license information.

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests to improve the Medical Agent.
