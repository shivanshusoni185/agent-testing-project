"""
Example: Using the Task Agent

The Task Agent is best for:
- Executing tests, builds, lints
- Installing dependencies
- Running CLI commands
- Returns brief success, full output on failure
"""

from src.agent_client import TaskAgent


def example_run_tests():
    """Example: Run tests"""
    print("\n=== Example 1: Run Tests ===")
    
    agent = TaskAgent(name="test-runner")
    result = agent.run(
        prompt="Run pytest on all tests",
        timeout=60
    )
    
    print(f"Agent: {agent.name}")
    print(f"Command: {result.data['command']}")
    print(f"Status: {result.data['status']}")
    print(f"Exit Code: {result.data['exit_code']}")
    print(f"Execution time: {result.execution_time:.2f}s")


def example_install_dependencies():
    """Example: Install dependencies"""
    print("\n=== Example 2: Install Dependencies ===")
    
    agent = TaskAgent(name="dependency-installer")
    result = agent.run(
        prompt="pip install -r requirements.txt",
        timeout=120
    )
    
    print(f"Command executed: {result.data['command']}")
    print(f"Status: {result.data['status']}")
    print(f"Output: {result.data['output']}")


def example_build_project():
    """Example: Build project"""
    print("\n=== Example 3: Build Project ===")
    
    agent = TaskAgent(name="builder")
    result = agent.run(
        prompt="Build project and run checks",
        working_dir="."
    )
    
    print(f"Build status: {result.data['status']}")
    print(f"Exit code: {result.data['exit_code']}")
    print(f"Success: {result.success}")


def example_batch_commands():
    """Example: Execute multiple commands"""
    print("\n=== Example 4: Batch Commands ===")
    
    commands = [
        ("Run linter", "pytest --co -q"),
        ("Check style", "python -m py_compile src/"),
        ("Run tests", "pytest tests/ -v"),
    ]
    
    agent = TaskAgent(name="batch-runner")
    
    for name, command in commands:
        print(f"\nExecuting: {name}")
        result = agent.run(prompt=command)
        print(f"- Status: {result.data['status']}")
        print(f"- Exit code: {result.data['exit_code']}")
        print(f"- Time: {result.execution_time:.2f}s")


if __name__ == "__main__":
    print("=" * 50)
    print("Task Agent Examples")
    print("=" * 50)
    
    example_run_tests()
    example_install_dependencies()
    example_build_project()
    example_batch_commands()
    
    print("\n" + "=" * 50)
    print("Examples completed!")
    print("=" * 50)
