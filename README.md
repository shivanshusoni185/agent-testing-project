# VS Code Copilot CLI Agent Testing Project

A Python project demonstrating and testing different Copilot CLI agent modes and workflows.

## Project Structure

```
agent_testing/
├── tests/
│   ├── __init__.py
│   ├── test_explore_agent.py      # Tests for explore agent workflows
│   ├── test_task_agent.py         # Tests for task agent workflows
│   ├── test_general_purpose_agent.py # Tests for general-purpose agent
│   └── test_code_review_agent.py  # Tests for code-review agent
├── examples/
│   ├── explore_example.py         # Example: codebase exploration
│   ├── task_example.py            # Example: executing tasks
│   ├── general_purpose_example.py # Example: complex multi-step tasks
│   └── code_review_example.py     # Example: code review workflow
├── src/
│   ├── __init__.py
│   ├── agent_client.py            # Client for interacting with Copilot CLI agents
│   ├── test_scenarios.py          # Predefined test scenarios
│   └── utils.py                   # Utility functions
├── requirements.txt
├── pytest.ini
└── README.md
```

## Agent Types

### 1. **Explore Agent** (Haiku model)
- Fast codebase exploration and research
- Best for: Finding files, understanding structure, parallel research threads
- Tools: grep, glob, view, bash/powershell

### 2. **Task Agent** (Haiku model)
- Execute commands with verbose output on failure
- Best for: Tests, builds, lints, dependency installs
- Returns brief success summaries, full output on failure

### 3. **General-Purpose Agent** (Sonnet model)
- Full-capability agent for complex multi-step tasks
- Best for: Complex workflows, complete toolset needed
- Runs in separate context window

### 4. **Code-Review Agent**
- High-signal code review (bugs, security, logic only)
- Best for: Reviewing changes, analyzing diffs
- Ignores style/formatting issues

## Getting Started

### Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

### Running Tests

```bash
# Run all tests
pytest

# Run specific agent tests
pytest tests/test_explore_agent.py -v

# Run with coverage
pytest --cov=src tests/
```

### Running Examples

```bash
# Explore agent example
python examples/explore_example.py

# Task agent example
python examples/task_example.py

# General-purpose agent example
python examples/general_purpose_example.py

# Code review agent example
python examples/code_review_example.py
```

## Example Workflows

### Explore Agent: Find All Test Files
```python
from src.agent_client import ExploreAgent

agent = ExploreAgent(name="test-finder")
result = agent.run(
    prompt="Find all Python test files in the src/ directory"
)
print(result)
```

### Task Agent: Run Tests
```python
from src.agent_client import TaskAgent

agent = TaskAgent(name="test-runner")
result = agent.run(
    prompt="Run pytest on all tests and report results"
)
```

### General-Purpose Agent: Complex Analysis
```python
from src.agent_client import GeneralPurposeAgent

agent = GeneralPurposeAgent(name="analyzer")
result = agent.run(
    prompt="Analyze the codebase for performance bottlenecks"
)
```

## Key Concepts

- **Stateless Agents**: Sub-agents don't retain state—provide complete context
- **Parallel Execution**: Launch independent agents in parallel for efficiency
- **Task Delegation**: Delegate scope to agents; don't investigate duplicates
- **Batch Operations**: Use agents for batch items (e.g., PR comments, file edits)

## Integration with VS Code

This project is designed to work with the Copilot CLI runtime in VS Code. Ensure:
- Copilot CLI is installed
- VS Code is configured with agent capabilities
- Proper authentication is set up

## Resources

- [Copilot CLI Documentation](https://github.com/github/copilot-cli)
- [VS Code Agent Modes](https://code.visualstudio.com/)
- [Pytest Documentation](https://docs.pytest.org/)

## Testing Strategy

1. **Unit Tests**: Test individual agent functions
2. **Integration Tests**: Test agent workflows end-to-end
3. **Performance Tests**: Measure agent execution times
4. **Scenario Tests**: Test real-world use cases

## Contributing

Add new agent workflows and examples following the existing patterns.
