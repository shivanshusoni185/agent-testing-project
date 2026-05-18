"""Tests for General-Purpose Agent"""

import pytest
from src.agent_client import GeneralPurposeAgent, AgentResponse
from src.test_scenarios import get_scenarios_by_agent_type


@pytest.mark.general_purpose
class TestGeneralPurposeAgent:
    """Test suite for General-Purpose Agent"""

    def test_agent_initialization(self):
        """Test that general-purpose agent initializes correctly"""
        agent = GeneralPurposeAgent(name="analyzer")
        
        assert agent.name == "analyzer"
        assert agent.agent_type == "general-purpose"

    def test_agent_run_returns_response(self):
        """Test that agent run returns AgentResponse"""
        agent = GeneralPurposeAgent()
        response = agent.run(prompt="Analyze code")
        
        assert isinstance(response, AgentResponse)
        assert response.success is True

    def test_response_has_step_tracking(self):
        """Test response contains step execution tracking"""
        agent = GeneralPurposeAgent()
        response = agent.run(prompt="Multi-step task")
        
        assert "steps_executed" in response.data
        assert "final_status" in response.data
        assert isinstance(response.data["steps_executed"], list)

    def test_final_status_values(self):
        """Test that final status has valid values"""
        agent = GeneralPurposeAgent()
        response = agent.run(prompt="Task")
        
        assert response.data["final_status"] in ["completed", "failed", "partial"]

    def test_with_context_kwarg(self):
        """Test agent run with context kwarg"""
        agent = GeneralPurposeAgent()
        context = {"project_type": "python", "framework": "pytest"}
        response = agent.run(
            prompt="Analyze project",
            context=context
        )
        
        assert response.success is True

    @pytest.mark.parametrize("task", [
        "Refactor authentication module",
        "Improve performance bottlenecks",
        "Create API documentation",
    ])
    def test_complex_tasks(self, task):
        """Test general-purpose agent with complex tasks"""
        agent = GeneralPurposeAgent()
        response = agent.run(prompt=task)
        
        assert response.success is True
        assert "results" in response.data


@pytest.mark.general_purpose
@pytest.mark.integration
class TestGeneralPurposeAgentScenarios:
    """Integration tests using predefined scenarios"""

    def test_all_general_purpose_scenarios(self):
        """Test all general-purpose agent scenarios"""
        scenarios = get_scenarios_by_agent_type("general-purpose")
        agent = GeneralPurposeAgent()
        
        for scenario in scenarios:
            response = agent.run(prompt=scenario.prompt)
            
            assert response.success is True
            # Verify expected fields
            for field in scenario.expected_fields:
                assert field in response.data
