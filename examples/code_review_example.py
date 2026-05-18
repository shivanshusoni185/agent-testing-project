"""
Example: Using the Code Review Agent

The Code Review Agent is best for:
- Reviewing code changes and pull requests
- Finding bugs, security vulnerabilities, and logic errors
- High-signal reviews (ignores style/formatting)
- Analyzing diffs and change impacts
"""

from src.agent_client import CodeReviewAgent


def example_review_code_changes():
    """Example: Review code changes"""
    print("\n=== Example 1: Review Code Changes ===")
    
    agent = CodeReviewAgent(name="reviewer")
    result = agent.run(
        prompt="Review the following code changes for bugs and security issues",
        file_path="src/auth.py"
    )
    
    print(f"Agent: {agent.name}")
    print(f"Issues found: {len(result.data['issues_found'])}")
    print(f"Severity breakdown: {result.data['severity_counts']}")
    print(f"Quality assessment: {result.data.get('overall_quality', 'N/A')}")
    print(f"Execution time: {result.execution_time:.2f}s")


def example_security_audit():
    """Example: Security audit"""
    print("\n=== Example 2: Security Audit ===")
    
    agent = CodeReviewAgent(name="security-auditor")
    result = agent.run(
        prompt="Perform a security audit focusing on authentication and data handling"
    )
    
    print(f"Issues found: {len(result.data['issues_found'])}")
    
    severity = result.data['severity_counts']
    if severity['critical'] > 0:
        print(f"⚠ Critical issues: {severity['critical']}")
    if severity['high'] > 0:
        print(f"⚠ High priority issues: {severity['high']}")
    
    print(f"Recommendations: {len(result.data['recommendations'])}")


def example_review_pull_request():
    """Example: Review pull request"""
    print("\n=== Example 3: Review Pull Request ===")
    
    agent = CodeReviewAgent(name="pr-reviewer")
    
    diff = """
    --- a/src/api.py
    +++ b/src/api.py
    @@ -10,5 +10,7 @@
     def get_user(user_id):
    -    return db.query(f"SELECT * FROM users WHERE id={user_id}")
    +    query = "SELECT * FROM users WHERE id=?"
    +    return db.query(query, (user_id,))
    """
    
    result = agent.run(
        prompt="Review this pull request for bugs and security",
        diff=diff
    )
    
    print(f"Issues found: {len(result.data['issues_found'])}")
    print(f"Overall quality: {result.data.get('overall_quality', 'good')}")


def example_batch_code_reviews():
    """Example: Review multiple files"""
    print("\n=== Example 4: Batch Code Reviews ===")
    
    files = [
        ("src/auth.py", "Authentication module"),
        ("src/database.py", "Database layer"),
        ("src/api.py", "API endpoints"),
    ]
    
    agent = CodeReviewAgent(name="batch-reviewer")
    
    total_issues = 0
    for file_path, description in files:
        print(f"\nReviewing: {description} ({file_path})")
        result = agent.run(
            prompt=f"Review {description}",
            file_path=file_path
        )
        issues = len(result.data['issues_found'])
        total_issues += issues
        print(f"- Issues: {issues}")
        print(f"- Time: {result.execution_time:.2f}s")
    
    print(f"\nTotal issues across all files: {total_issues}")


if __name__ == "__main__":
    print("=" * 50)
    print("Code Review Agent Examples")
    print("=" * 50)
    
    example_review_code_changes()
    example_security_audit()
    example_review_pull_request()
    example_batch_code_reviews()
    
    print("\n" + "=" * 50)
    print("Examples completed!")
    print("=" * 50)
