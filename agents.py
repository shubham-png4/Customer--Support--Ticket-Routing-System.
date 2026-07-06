import os
import yaml
from crewai import Agent

# Load configurations
config_path = os.path.join(os.path.dirname(__file__), '../config/agents.yaml')
with open(config_path, 'r') as f:
    config = yaml.safe_load(f)

# Define Agents
class SupportAgents:
    def classifier(self):
        return Agent(
            role=config['classifier_agent']['role'],
            goal=config['classifier_agent']['goal'],
            backstory=config['classifier_agent']['backstory'],
            verbose=True
        )
        
    def responder(self):
        return Agent(
            role=config['responder_agent']['role'],
            goal=config['responder_agent']['goal'],
            backstory=config['responder_agent']['backstory'],
            verbose=True
        )