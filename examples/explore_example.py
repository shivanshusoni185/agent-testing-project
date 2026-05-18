"""
Example: Using the Explore Agent

The Explore Agent is best for:
- Fast codebase exploration and research
- Finding files by patterns
- Understanding project structure
- Parallel research threads
"""

from src.agent_client import ExploreAgent
from src.utils import log_agent_call, format_agent_output


def example_find_files():
    """Example: Find all Python files"""
    print("\n=== Example 1: Find Python Files ===")
    
    agent = ExploreAgent(name="file-finder")
    result = agent.run(
        prompt="Find all Python test files in the project",
        paths=["tests/", "src/"]
    )
    
    print(f"Agent: {agent.name}")
    print(f"Success: {result.success}")
    print(f"Execution time: {result.execution_time:.2f}s")
    print(f"Found files: {result.data.get('found_files', [])}")
    print(f"Analysis: {result.data.get('analysis', '')}")


def example_understand_structure():
    """Example: Understand project structure"""
    print("\n=== Example 2: Understand Project Structure ===")
    
    agent = ExploreAgent(name="structure-analyzer")
    result = agent.run(
        prompt="Analyze the project structure and describe the directory layout"
    )
    
    print(f"Agent: {agent.name}")
    print(f"Success: {result.success}")
    print(f"Timestamp: {result.timestamp}")
    print(f"Results: {result.data}")


def example_search_patterns():
    """Example: Search for specific patterns"""
    print("\n=== Example 3: Search for Patterns ===")
    
    agent = ExploreAgent(name="pattern-searcher")
    
    patterns = [
        "Find all TODO comments in src/",
        "Find all test files matching test_*.py",
        "Find all config files",
    ]
    
    for pattern in patterns:
        print(f"\nSearching: {pattern}")
        result = agent.run(prompt=pattern)
        print(f"- Status: {'✓' if result.success else '✗'}")
        print(f"- Execution: {result.execution_time:.2f}s")


def example_parallel_exploration():
    """Example: Parallel exploration threads"""
    print("\n=== Example 4: Parallel Exploration ===")
    
    # In a real scenario, these would run in parallel
    agents = [
        (ExploreAgent(name="tests-finder"), "Find all test files"),
        (ExploreAgent(name="configs-finder"), "Find all config files"),
        (ExploreAgent(name="docs-finder"), "Find all documentation files"),
    ]
    
    for agent, task in agents:
        result = agent.run(prompt=task)
        print(f"{agent.name}: {result.success} ({result.execution_time:.2f}s)")


if __name__ == "__main__":
    print("=" * 50)
    print("Explore Agent Examples")
    print("=" * 50)
    
    example_find_files()
    example_understand_structure()
    example_search_patterns()
    example_parallel_exploration()
    
    print("\n" + "=" * 50)
    print("Examples completed!")
    print("=" * 50)
