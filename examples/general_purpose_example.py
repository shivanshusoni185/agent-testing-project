"""
Example: Using the General-Purpose Agent

The General-Purpose Agent is best for:
- Complex multi-step tasks requiring many steps
- Tasks needing the complete toolset
- Long-running analysis and transformations
- Runs in separate context window
"""

from src.agent_client import GeneralPurposeAgent


def example_code_analysis():
    """Example: Comprehensive code analysis"""
    print("\n=== Example 1: Code Analysis ===")
    
    agent = GeneralPurposeAgent(name="code-analyzer")
    result = agent.run(
        prompt="Analyze the codebase for potential improvements and performance issues"
    )
    
    print(f"Agent: {agent.name}")
    print(f"Status: {result.data['final_status']}")
    print(f"Steps executed: {len(result.data['steps_executed'])}")
    print(f"Results: {result.data['results']}")
    print(f"Execution time: {result.execution_time:.2f}s")


def example_refactoring_plan():
    """Example: Create refactoring plan"""
    print("\n=== Example 2: Refactoring Plan ===")
    
    agent = GeneralPurposeAgent(name="refactoring-planner")
    result = agent.run(
        prompt="Create a comprehensive refactoring plan for the codebase",
        context={"focus_area": "code organization"}
    )
    
    print(f"Final status: {result.data['final_status']}")
    print(f"Steps: {len(result.data['steps_executed'])}")
    print(f"Recommendations: {result.data['results']}")


def example_documentation_generation():
    """Example: Generate documentation"""
    print("\n=== Example 3: Documentation Generation ===")
    
    agent = GeneralPurposeAgent(name="doc-generator")
    result = agent.run(
        prompt="Generate comprehensive API documentation from the codebase"
    )
    
    print(f"Task completed: {result.data['final_status']}")
    print(f"Execution time: {result.execution_time:.2f}s")
    print(f"Output: {result.data['results']}")


def example_multi_step_workflow():
    """Example: Multi-step workflow"""
    print("\n=== Example 4: Multi-Step Workflow ===")
    
    agent = GeneralPurposeAgent(name="workflow-executor")
    
    workflow_steps = [
        "Analyze current state",
        "Identify issues",
        "Create action plan",
        "Execute changes",
        "Verify results",
    ]
    
    result = agent.run(
        prompt="Execute comprehensive code quality improvement workflow",
        steps=workflow_steps
    )
    
    print(f"Workflow status: {result.data['final_status']}")
    print(f"Steps executed: {result.data['steps_executed']}")
    for i, step in enumerate(result.data['steps_executed'], 1):
        print(f"  {i}. {step}")


if __name__ == "__main__":
    print("=" * 50)
    print("General-Purpose Agent Examples")
    print("=" * 50)
    
    example_code_analysis()
    example_refactoring_plan()
    example_documentation_generation()
    example_multi_step_workflow()
    
    print("\n" + "=" * 50)
    print("Examples completed!")
    print("=" * 50)
