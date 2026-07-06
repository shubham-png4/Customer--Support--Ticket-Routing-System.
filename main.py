import os
from dotenv import load_dotenv
from crewai import Crew, Process
from agents import SupportAgents
from tasks import SupportTasks

# Load environment variables (API Keys)
load_dotenv()

def run_routing_system():
    # Initialize agents and tasks
    agents = SupportAgents()
    tasks = SupportTasks()
    
    ticket_classifier = agents.classifier()
    auto_responder = agents.responder()
    
    # Sample incoming ticket
    sample_ticket = "Hey! I was charged twice for my subscription this month. This is unacceptable, please refund me immediately!"
    
    # Define execution order
    task1 = tasks.classification_task(ticket_classifier, sample_ticket)
    task2 = tasks.execution_task(auto_responder, "Output of Task 1", sample_ticket)
    
    # Create the Crew
    support_crew = Crew(
        agents=[ticket_classifier, auto_responder],
        tasks=[task1, task2],
        process=Process.sequential
    )
    
    # Run the system
    result = support_crew.kickoff()
    print("\n--- FINAL AUTOMATED RESPONSE ---")
    print(result)

if __name__ == "__main__":
    run_routing_system()