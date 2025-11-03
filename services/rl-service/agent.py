import numpy as np
import random
from collections import deque
import json
import os

class QLearningAgent:
    """Q-Learning agent for tech stack recommendation"""
    
    def __init__(self, state_size, action_size):
        self.state_size = state_size
        self.action_size = action_size
        
        # Q-Learning parameters
        self.gamma = 0.95    # Discount rate
        self.epsilon = 1.0   # Exploration rate
        self.epsilon_min = 0.01
        self.epsilon_decay = 0.995
        self.learning_rate = 0.1
        
        # Q-table: stores Q-values for state-action pairs
        self.q_table = {}
        
        # Experience replay memory
        self.memory = deque(maxlen=2000)
        
        # Training statistics
        self.total_episodes = 0
        self.total_rewards = []
        
    def _state_to_key(self, state):
        """Convert state array to hashable key"""
        # Discretize continuous state values for Q-table
        if isinstance(state, np.ndarray):
            state = state.tolist()
        
        # Round values to reduce state space
        discretized = tuple([int(round(s)) for s in state])
        return discretized
    
    def get_action(self, state):
        """Choose action using epsilon-greedy policy"""
        state_key = self._state_to_key(state)
        
        # Exploration: choose random action
        if random.random() <= self.epsilon:
            return random.randrange(self.action_size)
        
        # Exploitation: choose best known action
        if state_key not in self.q_table:
            self.q_table[state_key] = np.zeros(self.action_size)
        
        # Return action with highest Q-value
        return int(np.argmax(self.q_table[state_key]))
    
    def train(self, state, action, reward, next_state, done):
        """Train agent using Q-Learning update rule"""
        state_key = self._state_to_key(state)
        next_state_key = self._state_to_key(next_state)
        
        # Initialize Q-values if not seen before
        if state_key not in self.q_table:
            self.q_table[state_key] = np.zeros(self.action_size)
        if next_state_key not in self.q_table:
            self.q_table[next_state_key] = np.zeros(self.action_size)
        
        # Q-Learning update: Q(s,a) = Q(s,a) + α[r + γ*max(Q(s',a')) - Q(s,a)]
        current_q = self.q_table[state_key][action]
        
        if done:
            target_q = reward
        else:
            max_next_q = np.max(self.q_table[next_state_key])
            target_q = reward + self.gamma * max_next_q
        
        # Update Q-value
        self.q_table[state_key][action] = current_q + self.learning_rate * (target_q - current_q)
        
        # Store experience in memory
        self.memory.append((state, action, reward, next_state, done))
        
        # Decay exploration rate
        if self.epsilon > self.epsilon_min:
            self.epsilon *= self.epsilon_decay
        
        return self.q_table[state_key][action]
    
    def update_from_feedback(self, state, action, user_rating):
        """Update Q-values based on user feedback"""
        # Convert user rating (1-5) to reward (-1 to 1)
        # 1 star = -1, 3 stars = 0, 5 stars = 1
        reward = (user_rating - 3) / 2
        
        # Train with user feedback
        self.train(state, action, reward, state, True)
        
        self.total_episodes += 1
        self.total_rewards.append(reward)
        
        return {
            'updated': True,
            'new_epsilon': self.epsilon,
            'total_episodes': self.total_episodes,
            'average_reward': float(np.mean(self.total_rewards[-100:])) if self.total_rewards else 0
        }
    
    def batch_train(self, batch_size=32):
        """Train on batch of experiences from memory"""
        if len(self.memory) < batch_size:
            return
        
        batch = random.sample(self.memory, batch_size)
        
        for state, action, reward, next_state, done in batch:
            self.train(state, action, reward, next_state, done)
    
    def get_q_values(self, state):
        """Get Q-values for all actions in given state"""
        state_key = self._state_to_key(state)
        
        if state_key not in self.q_table:
            return np.zeros(self.action_size).tolist()
        
        return self.q_table[state_key].tolist()
    
    def get_best_action(self, state):
        """Get best action for given state (no exploration)"""
        state_key = self._state_to_key(state)
        
        if state_key not in self.q_table:
            self.q_table[state_key] = np.zeros(self.action_size)
        
        return int(np.argmax(self.q_table[state_key]))
    
    def save(self, filepath='q_table.json'):
        """Save Q-table and agent parameters"""
        try:
            # Convert Q-table to serializable format
            q_table_serializable = {
                str(k): v.tolist() if isinstance(v, np.ndarray) else v
                for k, v in self.q_table.items()
            }
            
            data = {
                'q_table': q_table_serializable,
                'epsilon': self.epsilon,
                'total_episodes': self.total_episodes,
                'total_rewards': self.total_rewards[-1000:],  # Save last 1000 rewards
                'state_size': self.state_size,
                'action_size': self.action_size
            }
            
            with open(filepath, 'w') as f:
                json.dump(data, f, indent=2)
            
            return True
        except Exception as e:
            print(f"Error saving Q-table: {e}")
            return False
    
    def load(self, filepath='q_table.json'):
        """Load Q-table and agent parameters"""
        try:
            if not os.path.exists(filepath):
                print(f"Q-table file not found: {filepath}")
                return False
            
            with open(filepath, 'r') as f:
                data = json.load(f)
            
            # Restore Q-table
            self.q_table = {
                eval(k): np.array(v) for k, v in data['q_table'].items()
            }
            
            self.epsilon = data.get('epsilon', self.epsilon)
            self.total_episodes = data.get('total_episodes', 0)
            self.total_rewards = data.get('total_rewards', [])
            
            print(f"Loaded Q-table with {len(self.q_table)} states")
            print(f"Episodes: {self.total_episodes}, Epsilon: {self.epsilon:.4f}")
            
            return True
        except Exception as e:
            print(f"Error loading Q-table: {e}")
            return False
    
    def get_statistics(self):
        """Get training statistics"""
        recent_rewards = self.total_rewards[-100:] if self.total_rewards else []
        
        return {
            'total_episodes': self.total_episodes,
            'total_states_explored': len(self.q_table),
            'current_epsilon': float(self.epsilon),
            'average_recent_reward': float(np.mean(recent_rewards)) if recent_rewards else 0,
            'max_reward': float(max(self.total_rewards)) if self.total_rewards else 0,
            'min_reward': float(min(self.total_rewards)) if self.total_rewards else 0
        }
    
    def reset_exploration(self):
        """Reset exploration rate to encourage more exploration"""
        self.epsilon = max(0.5, self.epsilon)
        return self.epsilon
