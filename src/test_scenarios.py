"""Predefined test scenarios for agent testing"""

from dataclasses import dataclass
from typing import List, Dict, Any


@dataclass
class TestScenario:
    """Represents a test scenario for agent testing"""
    name: str
    description: str
    agent_type: str
    prompt: str
    expected_fields: List[str]
    tags: List[str]


# Explore Agent Scenarios
EXPLORE_FIND_FILES = TestScenario(
    name="find_python_files",
    description="Find all Python files in src directory",
    agent_type="explore",
    prompt="Find all Python files in the src/ directory",
    expected_fields=["found_files", "analysis"],
    tags=["explore", "file-search"],
)

EXPLORE_UNDERSTAND_STRUCTURE = TestScenario(
    name="understand_structure",
    description="Understand project structure",
    agent_type="explore",
    prompt="Analyze the project structure and summarize directory organization",
    expected_fields=["analysis", "structure"],
    tags=["explore", "structure"],
)

# Task Agent Scenarios
TASK_RUN_TESTS = TestScenario(
    name="run_tests",
    description="Run all tests with pytest",
    agent_type="task",
    prompt="Run pytest on all tests and report results",
    expected_fields=["status", "exit_code", "output"],
    tags=["task", "testing"],
)

TASK_INSTALL_DEPS = TestScenario(
    name="install_dependencies",
    description="Install project dependencies",
    agent_type="task",
    prompt="Install all dependencies from requirements.txt",
    expected_fields=["status", "exit_code"],
    tags=["task", "dependencies"],
)

# General-Purpose Agent Scenarios
GP_CODE_ANALYSIS = TestScenario(
    name="code_analysis",
    description="Perform comprehensive code analysis",
    agent_type="general-purpose",
    prompt="Analyze the codebase for potential improvements and performance issues",
    expected_fields=["results", "recommendations"],
    tags=["general-purpose", "analysis"],
)

GP_REFACTORING = TestScenario(
    name="refactoring_plan",
    description="Create refactoring plan",
    agent_type="general-purpose",
    prompt="Create a refactoring plan to improve code organization",
    expected_fields=["steps_executed", "final_status"],
    tags=["general-purpose", "refactoring"],
)

# Code Review Scenarios
CR_REVIEW_CHANGES = TestScenario(
    name="review_code_changes",
    description="Review code changes",
    agent_type="code-review",
    prompt="Review the following code changes for bugs and security issues",
    expected_fields=["issues_found", "recommendations"],
    tags=["code-review", "quality"],
)

CR_SECURITY_AUDIT = TestScenario(
    name="security_audit",
    description="Security audit of code",
    agent_type="code-review",
    prompt="Perform a security audit of the authentication module",
    expected_fields=["issues_found", "severity_counts"],
    tags=["code-review", "security"],
)


# Scenario collections
EXPLORE_SCENARIOS = [EXPLORE_FIND_FILES, EXPLORE_UNDERSTAND_STRUCTURE]
TASK_SCENARIOS = [TASK_RUN_TESTS, TASK_INSTALL_DEPS]
GENERAL_PURPOSE_SCENARIOS = [GP_CODE_ANALYSIS, GP_REFACTORING]
CODE_REVIEW_SCENARIOS = [CR_REVIEW_CHANGES, CR_SECURITY_AUDIT]

ALL_SCENARIOS = (
    EXPLORE_SCENARIOS
    + TASK_SCENARIOS
    + GENERAL_PURPOSE_SCENARIOS
    + CODE_REVIEW_SCENARIOS
)


def get_scenarios_by_agent_type(agent_type: str) -> List[TestScenario]:
    """Get all scenarios for a specific agent type"""
    return [s for s in ALL_SCENARIOS if s.agent_type == agent_type]


def get_scenarios_by_tag(tag: str) -> List[TestScenario]:
    """Get all scenarios with a specific tag"""
    return [s for s in ALL_SCENARIOS if tag in s.tags]
