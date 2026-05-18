"""Tests for Task Agent"""

import pytest
from src.agent_client import TaskAgent, AgentResponse
from src.test_scenarios import get_scenarios_by_agent_type


@pytest.mark.task
class TestTaskAgent:
    """Test suite for Task Agent"""

    def test_agent_initialization(self):
        """Test that task agent initializes correctly"""
        agent = TaskAgent(name="test-runner")
        
        assert agent.name == "test-runner"
        assert agent.agent_type == "task"

    def test_agent_run_returns_response(self):
        """Test that agent run returns AgentResponse"""
        agent = TaskAgent()
        response = agent.run(prompt="Run tests")
        
        assert isinstance(response, AgentResponse)
        assert response.success is True

    def test_response_has_command_info(self):
        """Test response contains command information"""
        agent = TaskAgent()
        response = agent.run(prompt="pytest tests/")
        
        assert "command" in response.data
        assert "status" in response.data
        assert "exit_code" in response.data

    def test_exit_code_tracking(self):
        """Test that exit code is properly tracked"""
        agent = TaskAgent()
        response = agent.run(prompt="Valid command")
        
        assert isinstance(response.data["exit_code"], int)
        assert response.data["exit_code"] >= 0

    def test_with_timeout_kwarg(self):
        """Test agent run with timeout kwarg"""
        agent = TaskAgent()
        response = agent.run(
            prompt="Long running task",
            timeout=30
        )
        
        assert response.success is True

    @pytest.mark.parametrize("command", [
        "pytest tests/",
        "python -m pytest",
        "pip install -r requirements.txt",
    ])
    def test_various_commands(self, command):
        """Test task agent with various commands"""
        agent = TaskAgent()
        response = agent.run(prompt=command)
        
        assert response.success is True
        assert response.data["command"] == command


@pytest.mark.task
@pytest.mark.integration
class TestTaskAgentScenarios:
    """Integration tests using predefined scenarios"""

    def test_all_task_scenarios(self):
        """Test all task agent scenarios"""
        scenarios = get_scenarios_by_agent_type("task")
        agent = TaskAgent()
        
        for scenario in scenarios:
            response = agent.run(prompt=scenario.prompt)
            
            assert response.success is True
            # Verify expected fields
            for field in scenario.expected_fields:
                assert field in response.data
