from crewai import Task

class SupportTasks:
    def classification_task(self, agent, ticket_text):
        return Task(
            description=f"Analyze the following support ticket:\n'{ticket_text}'\nDetermine its category (Technical, Billing, General) and urgency (High, Medium, Low).",
            expected_output="A JSON object containing 'category' and 'urgency'.",
            agent=agent
        )

    def execution_task(self, agent, classification_result, ticket_text):
        return Task(
            description=f"Based on this ticket content: '{ticket_text}' and this classification: {classification_result}, write a professional reply template.",
            expected_output="A markdown formatted email draft addressing the customer's specific problem.",
            agent=agent
        )