import numpy as np
import json

class TechStackEnvironment:
    """Environment for tech stack recommendation using RL"""
    
    def __init__(self):
        self.state_size = 6  # project features
        self.action_size = 20  # number of possible tech combinations
        
        # Define possible tech stacks
        self.backends = ['Django', 'Flask', 'FastAPI', 'Node.js', 'Spring Boot']
        self.frontends = ['React', 'Vue', 'Angular', 'Svelte']
        self.databases = ['PostgreSQL', 'MongoDB', 'MySQL', 'Redis', 'SQLite']
        self.deployments = ['Docker', 'Kubernetes', 'AWS', 'Heroku']
        
        # Generate tech stack combinations
        self.tech_stacks = self._generate_tech_combinations()
        
        # Compatibility matrix (simplified)
        self.compatibility_scores = self._initialize_compatibility()
        
        self.current_state = None
        
    def _generate_tech_combinations(self):
        """Generate 20 common tech stack combinations"""
        combinations = [
            {'backend': 'Django', 'frontend': 'React', 'database': 'PostgreSQL', 'deployment': 'Docker'},
            {'backend': 'Flask', 'frontend': 'React', 'database': 'PostgreSQL', 'deployment': 'Docker'},
            {'backend': 'FastAPI', 'frontend': 'React', 'database': 'MongoDB', 'deployment': 'Docker'},
            {'backend': 'Node.js', 'frontend': 'Vue', 'database': 'MongoDB', 'deployment': 'Docker'},
            {'backend': 'Django', 'frontend': 'Vue', 'database': 'MySQL', 'deployment': 'Heroku'},
            {'backend': 'Flask', 'frontend': 'Vue', 'database': 'SQLite', 'deployment': 'Heroku'},
            {'backend': 'FastAPI', 'frontend': 'React', 'database': 'PostgreSQL', 'deployment': 'Kubernetes'},
            {'backend': 'Spring Boot', 'frontend': 'Angular', 'database': 'PostgreSQL', 'deployment': 'Kubernetes'},
            {'backend': 'Node.js', 'frontend': 'React', 'database': 'Redis', 'deployment': 'Docker'},
            {'backend': 'Django', 'frontend': 'Angular', 'database': 'PostgreSQL', 'deployment': 'AWS'},
            {'backend': 'FastAPI', 'frontend': 'Vue', 'database': 'MongoDB', 'deployment': 'Docker'},
            {'backend': 'Flask', 'frontend': 'Svelte', 'database': 'MySQL', 'deployment': 'Heroku'},
            {'backend': 'Node.js', 'frontend': 'Angular', 'database': 'MongoDB', 'deployment': 'Kubernetes'},
            {'backend': 'Spring Boot', 'frontend': 'React', 'database': 'PostgreSQL', 'deployment': 'AWS'},
            {'backend': 'Django', 'frontend': 'React', 'database': 'PostgreSQL', 'deployment': 'Kubernetes'},
            {'backend': 'FastAPI', 'frontend': 'React', 'database': 'PostgreSQL', 'deployment': 'AWS'},
            {'backend': 'Flask', 'frontend': 'React', 'database': 'MySQL', 'deployment': 'Docker'},
            {'backend': 'Node.js', 'frontend': 'Vue', 'database': 'Redis', 'deployment': 'Docker'},
            {'backend': 'Django', 'frontend': 'Vue', 'database': 'PostgreSQL', 'deployment': 'Docker'},
            {'backend': 'Spring Boot', 'frontend': 'React', 'database': 'MySQL', 'deployment': 'Kubernetes'}
        ]
        return combinations
    
    def _initialize_compatibility(self):
        """Initialize compatibility scores for tech combinations"""
        return {
            ('Django', 'PostgreSQL'): 0.95,
            ('Django', 'MySQL'): 0.90,
            ('Flask', 'PostgreSQL'): 0.90,
            ('Flask', 'SQLite'): 0.85,
            ('Flask', 'MySQL'): 0.85,
            ('FastAPI', 'PostgreSQL'): 0.95,
            ('FastAPI', 'MongoDB'): 0.95,
            ('Node.js', 'MongoDB'): 0.95,
            ('Node.js', 'Redis'): 0.90,
            ('Node.js', 'PostgreSQL'): 0.85,
            ('Spring Boot', 'PostgreSQL'): 0.95,
            ('Spring Boot', 'MySQL'): 0.90,
        }
    
    def reset(self, project_requirements):
        """Reset environment with new project requirements"""
        self.current_state = self._encode_requirements(project_requirements)
        return self.current_state
    
    def _encode_requirements(self, requirements):
        """Encode project requirements into state vector"""
        # Encode categorical variables
        budget_map = {'low': 1, 'medium': 2, 'high': 3}
        scalability_map = {'low': 1, 'medium': 2, 'high': 3}
        security_map = {'low': 1, 'medium': 2, 'high': 3}
        
        state = [
            requirements.get('team_size', 5),
            budget_map.get(requirements.get('budget', 'medium').lower(), 2),
            requirements.get('timeline', 6),
            scalability_map.get(requirements.get('scalability_need', 'medium').lower(), 2),
            security_map.get(requirements.get('security_level', 'medium').lower(), 2),
            hash(requirements.get('project_type', 'web_app')) % 10  # Simple hash for project type
        ]
        
        return np.array(state, dtype=np.float32)
    
    def step(self, action):
        """Execute action and return next state, reward, done, info"""
        if action < 0 or action >= self.action_size:
            action = 0  # Default to first tech stack
        
        tech_stack = self.tech_stacks[action]
        
        # Calculate reward based on multiple factors
        reward = self._calculate_reward(self.current_state, tech_stack)
        
        # Episode ends after one recommendation
        done = True
        
        info = {
            'tech_stack': tech_stack,
            'reward_breakdown': self._get_reward_breakdown(self.current_state, tech_stack)
        }
        
        return self.current_state, reward, done, info
    
    def _calculate_reward(self, state, tech_stack):
        """Calculate reward for chosen tech stack"""
        reward = 0.0
        
        team_size = state[0]
        budget = state[1]  # 1=low, 2=medium, 3=high
        timeline = state[2]
        scalability = state[3]  # 1=low, 2=medium, 3=high
        security = state[4]  # 1=low, 2=medium, 3=high
        
        backend = tech_stack['backend']
        frontend = tech_stack['frontend']
        database = tech_stack['database']
        deployment = tech_stack['deployment']
        
        # 1. Compatibility reward
        compat_key = (backend, database)
        compatibility = self.compatibility_scores.get(compat_key, 0.7)
        reward += compatibility * 30
        
        # 2. Scalability match
        if scalability >= 2:  # Medium to high scalability
            if database in ['PostgreSQL', 'MongoDB'] and deployment in ['Kubernetes', 'AWS', 'Docker']:
                reward += 20
            if backend in ['Django', 'FastAPI', 'Spring Boot']:
                reward += 15
        else:  # Low scalability
            if database in ['SQLite', 'MySQL'] and deployment in ['Heroku', 'Docker']:
                reward += 15
        
        # 3. Budget appropriateness
        expensive_techs = ['Kubernetes', 'AWS', 'Spring Boot']
        moderate_techs = ['Docker', 'Django', 'FastAPI', 'React', 'Angular']
        cheap_techs = ['Heroku', 'Flask', 'Vue', 'Svelte', 'SQLite']
        
        if budget == 1:  # Low budget
            if any(tech in [backend, frontend, database, deployment] for tech in cheap_techs):
                reward += 15
            if any(tech in [deployment, backend] for tech in expensive_techs):
                reward -= 10
        elif budget == 3:  # High budget
            if any(tech in [deployment, backend] for tech in expensive_techs):
                reward += 15
        else:  # Medium budget
            if any(tech in [backend, frontend, deployment] for tech in moderate_techs):
                reward += 10
        
        # 4. Team size appropriateness
        if team_size <= 3:
            if frontend in ['Vue', 'Svelte'] and backend in ['Flask', 'FastAPI']:
                reward += 10
        elif team_size > 8:
            if frontend in ['React', 'Angular'] and backend in ['Django', 'Spring Boot']:
                reward += 10
        
        # 5. Timeline considerations
        fast_dev = ['Flask', 'FastAPI', 'React', 'Vue']
        if timeline <= 3:
            if any(tech in [backend, frontend] for tech in fast_dev):
                reward += 15
        
        # 6. Security match
        if security >= 2:  # Medium to high security
            if backend in ['Django', 'Spring Boot'] and database in ['PostgreSQL']:
                reward += 10
        
        # Normalize reward to range [0, 1]
        reward = max(0, min(100, reward))
        return reward / 100.0
    
    def _get_reward_breakdown(self, state, tech_stack):
        """Get detailed breakdown of reward calculation"""
        team_size = state[0]
        budget = state[1]
        timeline = state[2]
        scalability = state[3]
        security = state[4]
        
        return {
            'compatibility': 'High' if (tech_stack['backend'], tech_stack['database']) in self.compatibility_scores else 'Moderate',
            'scalability_match': 'Good' if scalability >= 2 else 'Basic',
            'budget_fit': ['Low', 'Medium', 'High'][int(budget) - 1],
            'team_size_appropriate': 'Yes' if team_size > 3 else 'Small team',
            'development_speed': 'Fast' if timeline <= 3 else 'Standard'
        }
    
    def get_action_space(self):
        """Get available actions (tech stacks)"""
        return self.tech_stacks
    
    def get_state_size(self):
        """Get size of state vector"""
        return self.state_size
    
    def get_action_size(self):
        """Get number of possible actions"""
        return self.action_size
