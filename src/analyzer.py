import os
from dataclasses import dataclass
from typing import Dict, List
import torch
from torch import nn
from github import Github

@dataclass
class RepositoryMetrics:
    commit_frequency: float
    code_churn: float
    test_coverage: float
    security_score: float
    technical_debt_score: float

class RepositoryAnalyzer:
    def __init__(self, repo_url: str, github_token: str = None):
        self.repo_url = repo_url
        self.github_token = github_token or os.getenv('GITHUB_TOKEN')
        self.github_client = Github(self.github_token)
        self.ml_model = self._initialize_ml_model()
    
    def _initialize_ml_model(self) -> nn.Module:
        """Initialize the ML model for predictions"""
        model = nn.Sequential(
            nn.Linear(10, 32),
            nn.ReLU(),
            nn.Linear(32, 16),
            nn.ReLU(),
            nn.Linear(16, 5)
        )
        return model
    
    def calculate_health_score(self) -> float:
        """Calculate overall repository health score"""
        metrics = self._collect_metrics()
        return self._compute_health_score(metrics)
    
    def predict_technical_debt(self) -> Dict[str, float]:
        """Predict future technical debt indicators"""
        current_metrics = self._collect_metrics()
        return self._predict_future_metrics(current_metrics)
