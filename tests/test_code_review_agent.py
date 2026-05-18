"""Tests for Code Review Agent"""

import pytest
from src.agent_client import CodeReviewAgent, AgentResponse
from src.test_scenarios import get_scenarios_by_agent_type


@pytest.mark.code_review
class TestCodeReviewAgent:
    """Test suite for Code Review Agent"""

    def test_agent_initialization(self):
        """Test that code review agent initializes correctly"""
        agent = CodeReviewAgent(name="reviewer")
        
        assert agent.name == "reviewer"
        assert agent.agent_type == "code-review"

    def test_agent_run_returns_response(self):
        """Test that agent run returns AgentResponse"""
        agent = CodeReviewAgent()
        response = agent.run(prompt="Review code")
        
        assert isinstance(response, AgentResponse)
        assert response.success is True

    def test_response_has_issue_tracking(self):
        """Test response contains issue tracking"""
        agent = CodeReviewAgent()
        response = agent.run(prompt="Review code changes")
        
        assert "issues_found" in response.data
        assert "severity_counts" in response.data
        assert isinstance(response.data["issues_found"], list)

    def test_severity_count_structure(self):
        """Test severity counts have proper structure"""
        agent = CodeReviewAgent()
        response = agent.run(prompt="Security review")
        
        severity = response.data["severity_counts"]
        assert "critical" in severity
        assert "high" in severity
        assert "medium" in severity

    def test_with_diff_kwarg(self):
        """Test agent run with diff content"""
        agent = CodeReviewAgent()
        diff = """
        + def new_function():
        +     return "code"
        - def old_function():
        -     pass
        """
        response = agent.run(
            prompt="Review diff",
            diff=diff
        )
        
        assert response.success is True

    @pytest.mark.parametrize("code_type", [
        "authentication module",
        "database query",
        "API endpoint",
        "utility function",
    ])
    def test_various_code_reviews(self, code_type):
        """Test code review agent with various code types"""
        agent = CodeReviewAgent()
        response = agent.run(prompt=f"Review {code_type}")
        
        assert response.success is True
        assert "quality" in response.data or "recommendations" in response.data


@pytest.mark.code_review
@pytest.mark.integration
class TestCodeReviewAgentScenarios:
    """Integration tests using predefined scenarios"""

    def test_all_code_review_scenarios(self):
        """Test all code review agent scenarios"""
        scenarios = get_scenarios_by_agent_type("code-review")
        agent = CodeReviewAgent()
        
        for scenario in scenarios:
            response = agent.run(prompt=scenario.prompt)
            
            assert response.success is True
            # Verify expected fields
            for field in scenario.expected_fields:
                assert field in response.data or field in dir(response)
