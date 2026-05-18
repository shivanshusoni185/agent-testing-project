"""Tests for Explore Agent"""

import pytest
from src.agent_client import ExploreAgent, AgentResponse
from src.test_scenarios import get_scenarios_by_agent_type


@pytest.mark.explore
class TestExploreAgent:
    """Test suite for Explore Agent"""

    def test_agent_initialization(self):
        """Test that explore agent initializes correctly"""
        agent = ExploreAgent(name="test-explorer")
        
        assert agent.name == "test-explorer"
        assert agent.agent_type == "explore"
        assert agent.last_response is None

    def test_agent_run_returns_response(self):
        """Test that agent run returns AgentResponse"""
        agent = ExploreAgent()
        response = agent.run(prompt="Find Python files in src/")
        
        assert isinstance(response, AgentResponse)
        assert response.success is True
        assert response.agent_name == agent.name

    def test_response_structure(self):
        """Test response has required fields"""
        agent = ExploreAgent()
        response = agent.run(prompt="Explore codebase")
        
        assert hasattr(response, "success")
        assert hasattr(response, "data")
        assert hasattr(response, "timestamp")
        assert hasattr(response, "execution_time")

    def test_execution_time_tracked(self):
        """Test that execution time is tracked"""
        agent = ExploreAgent()
        response = agent.run(prompt="Quick search")
        
        assert response.execution_time >= 0
        assert isinstance(response.execution_time, float)

    def test_last_response_updated(self):
        """Test that last response is updated"""
        agent = ExploreAgent()
        response = agent.run(prompt="Test prompt")
        
        assert agent.last_response == response

    def test_with_path_kwargs(self):
        """Test agent run with path kwargs"""
        agent = ExploreAgent()
        response = agent.run(
            prompt="Find files",
            paths=["src/", "tests/"]
        )
        
        assert response.success is True
        assert "search_paths" in response.data

    @pytest.mark.parametrize("prompt", [
        "Find all Python files",
        "Understand project structure",
        "Search for test files",
    ])
    def test_various_prompts(self, prompt):
        """Test agent with various prompts"""
        agent = ExploreAgent()
        response = agent.run(prompt=prompt)
        
        assert response.success is True
        assert prompt in response.data["analysis"]


@pytest.mark.explore
@pytest.mark.integration
class TestExploreAgentScenarios:
    """Integration tests using predefined scenarios"""

    def test_all_explore_scenarios(self):
        """Test all explore agent scenarios"""
        scenarios = get_scenarios_by_agent_type("explore")
        agent = ExploreAgent()
        
        for scenario in scenarios:
            response = agent.run(prompt=scenario.prompt)
            
            assert response.success is True
            # Check expected fields exist
            for field in scenario.expected_fields:
                assert field in response.data or field in dir(response)
