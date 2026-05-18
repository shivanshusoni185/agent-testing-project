"""Client interface for Copilot CLI agents"""

from typing import Optional, Dict, Any
from dataclasses import dataclass
from datetime import datetime
import json


@dataclass
class AgentResponse:
    """Standard response from an agent"""
    success: bool
    data: Any
    agent_name: str
    timestamp: str
    execution_time: float = 0.0


class BaseAgent:
    """Base class for all agent types"""

    def __init__(self, name: str, agent_type: str):
        self.name = name
        self.agent_type = agent_type
        self.last_response: Optional[AgentResponse] = None

    def run(self, prompt: str, **kwargs) -> AgentResponse:
        """Execute the agent with the given prompt"""
        raise NotImplementedError

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name='{self.name}', type='{self.agent_type}')"


class ExploreAgent(BaseAgent):
    """
    Fast agent for codebase exploration and research.
    
    Best for:
    - Finding files by pattern
    - Understanding code structure
    - Parallel research threads
    
    Tools: grep, glob, view, bash/powershell
    Model: Haiku
    """

    def __init__(self, name: str = "explorer"):
        super().__init__(name, "explore")

    def run(self, prompt: str, **kwargs) -> AgentResponse:
        """
        Run exploration task
        
        Args:
            prompt: Task description
            paths: Optional specific paths to search
            file_types: Optional file types to filter by
        """
        start_time = datetime.now()
        
        # Simulated response - in real implementation, 
        # this would invoke the actual Copilot CLI agent
        response_data = {
            "found_files": [],
            "analysis": f"Explored codebase for: {prompt}",
            "search_paths": kwargs.get("paths", ["."])
        }
        
        elapsed = (datetime.now() - start_time).total_seconds()
        
        response = AgentResponse(
            success=True,
            data=response_data,
            agent_name=self.name,
            timestamp=datetime.now().isoformat(),
            execution_time=elapsed,
        )
        
        self.last_response = response
        return response


class TaskAgent(BaseAgent):
    """
    Agent for executing commands and tasks.
    
    Best for:
    - Running tests, builds, lints
    - Installing dependencies
    - CLI command execution
    
    Returns brief success summary, full output on failure.
    Model: Haiku
    """

    def __init__(self, name: str = "task-runner"):
        super().__init__(name, "task")

    def run(self, prompt: str, **kwargs) -> AgentResponse:
        """
        Execute a task
        
        Args:
            prompt: Task description
            timeout: Optional timeout in seconds
            working_dir: Optional working directory
        """
        start_time = datetime.now()
        
        # Simulated response
        response_data = {
            "command": prompt,
            "status": "completed",
            "output": "Task executed successfully",
            "exit_code": 0,
        }
        
        elapsed = (datetime.now() - start_time).total_seconds()
        
        response = AgentResponse(
            success=True,
            data=response_data,
            agent_name=self.name,
            timestamp=datetime.now().isoformat(),
            execution_time=elapsed,
        )
        
        self.last_response = response
        return response


class GeneralPurposeAgent(BaseAgent):
    """
    Full-capability agent for complex multi-step tasks.
    
    Best for:
    - Complex workflows requiring multiple steps
    - Tasks needing complete toolset
    - Long-running analysis
    
    Runs in separate context window.
    Model: Sonnet
    """

    def __init__(self, name: str = "general-purpose"):
        super().__init__(name, "general-purpose")

    def run(self, prompt: str, **kwargs) -> AgentResponse:
        """
        Execute complex multi-step task
        
        Args:
            prompt: Task description
            context: Optional context data
            steps: Optional predefined steps
        """
        start_time = datetime.now()
        
        # Simulated response
        response_data = {
            "task": prompt,
            "steps_executed": [],
            "results": [],
            "final_status": "completed",
        }
        
        elapsed = (datetime.now() - start_time).total_seconds()
        
        response = AgentResponse(
            success=True,
            data=response_data,
            agent_name=self.name,
            timestamp=datetime.now().isoformat(),
            execution_time=elapsed,
        )
        
        self.last_response = response
        return response


class CodeReviewAgent(BaseAgent):
    """
    Agent for high-signal code review.
    
    Best for:
    - Reviewing code changes
    - Finding bugs and security issues
    - Analyzing pull requests
    
    Focuses on issues that matter (bugs, security, logic).
    Ignores style and formatting.
    Model: Default
    """

    def __init__(self, name: str = "code-reviewer"):
        super().__init__(name, "code-review")

    def run(self, prompt: str, **kwargs) -> AgentResponse:
        """
        Review code changes
        
        Args:
            prompt: Code or change description
            file_path: Optional file to review
            diff: Optional diff content
        """
        start_time = datetime.now()
        
        # Simulated response
        response_data = {
            "issues_found": [],
            "severity_counts": {"critical": 0, "high": 0, "medium": 0},
            "recommendations": [],
            "overall_quality": "good",
        }
        
        elapsed = (datetime.now() - start_time).total_seconds()
        
        response = AgentResponse(
            success=True,
            data=response_data,
            agent_name=self.name,
            timestamp=datetime.now().isoformat(),
            execution_time=elapsed,
        )
        
        self.last_response = response
        return response


def create_agent(agent_type: str, name: Optional[str] = None) -> BaseAgent:
    """Factory function to create agents"""
    agent_map = {
        "explore": ExploreAgent,
        "task": TaskAgent,
        "general-purpose": GeneralPurposeAgent,
        "code-review": CodeReviewAgent,
    }
    
    if agent_type not in agent_map:
        raise ValueError(f"Unknown agent type: {agent_type}")
    
    agent_class = agent_map[agent_type]
    return agent_class(name=name or agent_type)
