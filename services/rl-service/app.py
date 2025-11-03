from flask import Flask, request, jsonify
from flask_cors import CORS
from agent import QLearningAgent
from environment import TechStackEnvironment
import numpy as np
import os

app = Flask(__name__)
CORS(app)

# Initialize environment and agent
env = TechStackEnvironment()
agent = QLearningAgent(env.get_state_size(), env.get_action_size())

# Try to load existing Q-table
Q_TABLE_PATH = 'q_table.json'
if os.path.exists(Q_TABLE_PATH):
    agent.load(Q_TABLE_PATH)
    print("Loaded existing Q-table")
else:
    print("Starting with fresh Q-table")

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        'service': 'Reinforcement Learning Service',
        'status': 'running',
        'algorithm': 'Q-Learning',
        'state_size': env.get_state_size(),
        'action_size': env.get_action_size(),
        'statistics': agent.get_statistics(),
        'version': '1.0'
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'healthy',
        'agent_statistics': agent.get_statistics()
    })

@app.route('/recommend', methods=['POST'])
def recommend():
    """Get tech stack recommendation using RL agent"""
    try:
        data = request.json
        
        if not data:
            return jsonify({'error': 'No input data provided'}), 400
        
        # Reset environment with project requirements
        state = env.reset(data)
        
        # Get action from agent (epsilon-greedy)
        action = agent.get_action(state)
        
        # Get tech stack for this action
        tech_stack = env.tech_stacks[action]
        
        # Get Q-values for transparency
        q_values = agent.get_q_values(state)
        
        # Calculate expected reward (for info)
        _, reward, _, info = env.step(action)
        
        response = {
            'recommended_stack': tech_stack,
            'action_index': int(action),
            'confidence': float(1 - agent.epsilon),  # Higher when less exploration
            'expected_reward': float(reward),
            'reward_breakdown': info['reward_breakdown'],
            'exploration_rate': float(agent.epsilon),
            'q_value': float(q_values[action]) if action < len(q_values) else 0,
            'model': 'Q-Learning',
            'statistics': agent.get_statistics()
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'Error in RL recommendation'
        }), 500

@app.route('/feedback', methods=['POST'])
def receive_feedback():
    """Receive user feedback and update Q-values"""
    try:
        data = request.json
        
        if not data:
            return jsonify({'error': 'No feedback data provided'}), 400
        
        # Extract feedback data
        project_requirements = data.get('project_requirements', {})
        action = data.get('action', 0)
        user_rating = data.get('user_rating', 3)  # 1-5 scale
        
        # Validate rating
        if not (1 <= user_rating <= 5):
            return jsonify({'error': 'Rating must be between 1 and 5'}), 400
        
        # Get state
        state = env.reset(project_requirements)
        
        # Update agent with feedback
        update_result = agent.update_from_feedback(state, action, user_rating)
        
        # Save updated Q-table
        agent.save(Q_TABLE_PATH)
        
        return jsonify({
            'status': 'feedback_received',
            'update_result': update_result,
            'message': 'Agent learned from your feedback',
            'statistics': agent.get_statistics()
        })
        
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'Error processing feedback'
        }), 500

@app.route('/train', methods=['POST'])
def train_agent():
    """Train agent with simulated episodes"""
    try:
        data = request.json or {}
        episodes = data.get('episodes', 100)
        
        training_results = []
        
        # Simulate training episodes
        for episode in range(episodes):
            # Generate random project requirements
            project_requirements = {
                'team_size': np.random.randint(2, 15),
                'budget': np.random.choice(['low', 'medium', 'high']),
                'timeline': np.random.randint(2, 12),
                'scalability_need': np.random.choice(['low', 'medium', 'high']),
                'security_level': np.random.choice(['low', 'medium', 'high']),
                'project_type': np.random.choice(['web_app', 'mobile_api', 'enterprise_app'])
            }
            
            # Reset environment
            state = env.reset(project_requirements)
            
            # Agent chooses action
            action = agent.get_action(state)
            
            # Environment returns reward
            next_state, reward, done, info = env.step(action)
            
            # Train agent
            agent.train(state, action, reward, next_state, done)
            
            training_results.append({
                'episode': episode + 1,
                'reward': float(reward),
                'action': int(action),
                'tech_stack': info['tech_stack']
            })
        
        # Save updated Q-table
        agent.save(Q_TABLE_PATH)
        
        # Get statistics
        stats = agent.get_statistics()
        
        return jsonify({
            'status': 'training_complete',
            'episodes_trained': episodes,
            'statistics': stats,
            'sample_results': training_results[:10],  # First 10 episodes
            'average_reward': float(np.mean([r['reward'] for r in training_results]))
        })
        
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'Error during training'
        }), 500

@app.route('/q_values', methods=['POST'])
def get_q_values():
    """Get Q-values for a given state"""
    try:
        data = request.json
        
        if not data:
            return jsonify({'error': 'No input data provided'}), 400
        
        state = env.reset(data)
        q_values = agent.get_q_values(state)
        
        # Map Q-values to tech stacks
        tech_stack_q_values = []
        for i, q_val in enumerate(q_values):
            if i < len(env.tech_stacks):
                tech_stack_q_values.append({
                    'tech_stack': env.tech_stacks[i],
                    'q_value': float(q_val),
                    'action_index': i
                })
        
        # Sort by Q-value
        tech_stack_q_values.sort(key=lambda x: x['q_value'], reverse=True)
        
        return jsonify({
            'state': state.tolist(),
            'q_values': tech_stack_q_values,
            'best_action': int(agent.get_best_action(state))
        })
        
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'Error getting Q-values'
        }), 500

@app.route('/tech_stacks', methods=['GET'])
def get_tech_stacks():
    """Get all available tech stack combinations"""
    return jsonify({
        'tech_stacks': env.tech_stacks,
        'count': len(env.tech_stacks)
    })

@app.route('/statistics', methods=['GET'])
def get_statistics():
    """Get agent training statistics"""
    return jsonify(agent.get_statistics())

@app.route('/save_model', methods=['POST'])
def save_model():
    """Manually save the Q-table"""
    try:
        success = agent.save(Q_TABLE_PATH)
        
        if success:
            return jsonify({
                'status': 'saved',
                'message': f'Q-table saved to {Q_TABLE_PATH}',
                'statistics': agent.get_statistics()
            })
        else:
            return jsonify({
                'status': 'error',
                'message': 'Failed to save Q-table'
            }), 500
            
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'Error saving model'
        }), 500

@app.route('/reset_exploration', methods=['POST'])
def reset_exploration():
    """Reset exploration rate to encourage more exploration"""
    new_epsilon = agent.reset_exploration()
    
    return jsonify({
        'status': 'reset',
        'new_epsilon': float(new_epsilon),
        'message': 'Exploration rate increased'
    })

if __name__ == '__main__':
    print("Starting RL Service with Q-Learning")
    print(f"State size: {env.get_state_size()}")
    print(f"Action size: {env.get_action_size()}")
    print(f"Current epsilon: {agent.epsilon:.4f}")
    
    app.run(host='0.0.0.0', port=5003, debug=True)
