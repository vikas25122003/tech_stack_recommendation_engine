from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import requests
import json
import os

app = Flask(__name__)
CORS(app)

# Service URLs (can be overridden by environment variables)
PROLOG_SERVICE = os.environ.get('PROLOG_SERVICE', 'http://prolog-service:5001')
ML_SERVICE = os.environ.get('ML_SERVICE', 'http://ml-service:5002')
RL_SERVICE = os.environ.get('RL_SERVICE', 'http://rl-service:5003')

# Fallback to localhost if running without Docker
if 'prolog-service' not in PROLOG_SERVICE and 'localhost' not in PROLOG_SERVICE:
    PROLOG_SERVICE = 'http://localhost:5001'
    ML_SERVICE = 'http://localhost:5002'
    RL_SERVICE = 'http://localhost:5003'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/results')
def results():
    return render_template('results.html')

@app.route('/health', methods=['GET'])
def health():
    """Check health of all services"""
    services_status = {}
    
    try:
        resp = requests.get(f'{PROLOG_SERVICE}/health', timeout=2)
        services_status['prolog'] = 'healthy' if resp.status_code == 200 else 'unhealthy'
    except:
        services_status['prolog'] = 'unavailable'
    
    try:
        resp = requests.get(f'{ML_SERVICE}/health', timeout=2)
        services_status['ml'] = 'healthy' if resp.status_code == 200 else 'unhealthy'
    except:
        services_status['ml'] = 'unavailable'
    
    try:
        resp = requests.get(f'{RL_SERVICE}/health', timeout=2)
        services_status['rl'] = 'healthy' if resp.status_code == 200 else 'unhealthy'
    except:
        services_status['rl'] = 'unavailable'
    
    overall_healthy = all(status == 'healthy' for status in services_status.values())
    
    return jsonify({
        'status': 'healthy' if overall_healthy else 'degraded',
        'services': services_status
    })

@app.route('/recommend', methods=['POST'])
def recommend():
    """Main recommendation endpoint - orchestrates all services"""
    try:
        user_input = request.json
        
        if not user_input:
            return jsonify({'error': 'No input data provided'}), 400
        
        results = {
            'input': user_input,
            'prolog': None,
            'ml': None,
            'rl': None,
            'final_recommendation': None,
            'errors': []
        }
        
        # Step 1: Get Prolog reasoning
        try:
            prolog_response = requests.post(
                f'{PROLOG_SERVICE}/reason',
                json=user_input,
                timeout=5
            )
            if prolog_response.status_code == 200:
                results['prolog'] = prolog_response.json()
            else:
                results['errors'].append(f"Prolog service error: {prolog_response.status_code}")
        except Exception as e:
            results['errors'].append(f"Prolog service unavailable: {str(e)}")
        
        # Step 2: Get ML predictions
        try:
            features = extract_features(user_input)
            
            # Classification
            ml_classification = requests.post(
                f'{ML_SERVICE}/classify',
                json={'features': features},
                timeout=5
            )
            
            # Clustering
            ml_clustering = requests.post(
                f'{ML_SERVICE}/cluster',
                json={'features': features[:5]},  # Clustering uses 5 features
                timeout=5
            )
            
            # Get tech stack from classification or prolog for success prediction
            backend = results['prolog']['backend'] if results['prolog'] else 'Flask'
            frontend = results['prolog']['frontend'] if results['prolog'] else 'React'
            database = results['prolog']['database'] if results['prolog'] else 'PostgreSQL'
            deployment = results['prolog']['deployment'] if results['prolog'] else 'Docker'
            
            # Success prediction
            ml_success = requests.post(
                f'{ML_SERVICE}/predict_success',
                json={
                    'features': features,
                    'recommended_backend': backend,
                    'recommended_frontend': frontend,
                    'recommended_database': database,
                    'recommended_deployment': deployment
                },
                timeout=5
            )
            
            results['ml'] = {
                'classification': ml_classification.json() if ml_classification.status_code == 200 else None,
                'clustering': ml_clustering.json() if ml_clustering.status_code == 200 else None,
                'success_prediction': ml_success.json() if ml_success.status_code == 200 else None
            }
            
        except Exception as e:
            results['errors'].append(f"ML service error: {str(e)}")
        
        # Step 3: Get RL recommendation
        try:
            rl_response = requests.post(
                f'{RL_SERVICE}/recommend',
                json=user_input,
                timeout=5
            )
            if rl_response.status_code == 200:
                results['rl'] = rl_response.json()
            else:
                results['errors'].append(f"RL service error: {rl_response.status_code}")
        except Exception as e:
            results['errors'].append(f"RL service unavailable: {str(e)}")
        
        # Step 4: Combine results into final recommendation
        final_recommendation = combine_recommendations(results)
        results['final_recommendation'] = final_recommendation
        
        return jsonify(results)
        
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'Error in orchestrator service'
        }), 500

@app.route('/feedback', methods=['POST'])
def submit_feedback():
    """Submit user feedback to RL service"""
    try:
        feedback_data = request.json
        
        if not feedback_data:
            return jsonify({'error': 'No feedback data provided'}), 400
        
        # Send feedback to RL service
        rl_response = requests.post(
            f'{RL_SERVICE}/feedback',
            json=feedback_data,
            timeout=5
        )
        
        if rl_response.status_code == 200:
            return jsonify({
                'status': 'success',
                'message': 'Feedback received and processed',
                'rl_response': rl_response.json()
            })
        else:
            return jsonify({
                'status': 'error',
                'message': 'Failed to process feedback'
            }), 500
            
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'Error submitting feedback'
        }), 500

@app.route('/train_ml', methods=['POST'])
def train_ml():
    """Trigger ML model training"""
    try:
        response = requests.post(
            f'{ML_SERVICE}/train',
            json={},
            timeout=30
        )
        
        if response.status_code == 200:
            return jsonify(response.json())
        else:
            return jsonify({
                'error': 'Training failed',
                'details': response.text
            }), 500
            
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'Error triggering ML training'
        }), 500

@app.route('/train_rl', methods=['POST'])
def train_rl():
    """Trigger RL agent training"""
    try:
        data = request.json or {}
        episodes = data.get('episodes', 100)
        
        response = requests.post(
            f'{RL_SERVICE}/train',
            json={'episodes': episodes},
            timeout=60
        )
        
        if response.status_code == 200:
            return jsonify(response.json())
        else:
            return jsonify({
                'error': 'Training failed',
                'details': response.text
            }), 500
            
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'Error triggering RL training'
        }), 500

def extract_features(user_input):
    """Convert user input to feature vector for ML models"""
    budget_map = {'low': 1, 'medium': 2, 'high': 3}
    scalability_map = {'low': 1, 'medium': 2, 'high': 3}
    security_map = {'low': 1, 'medium': 2, 'high': 3}
    project_type_map = {
        'web_app': 0, 'mobile_api': 1, 'enterprise_app': 2, 
        'startup_mvp': 3, 'ecommerce': 4, 'data_dashboard': 5,
        'realtime_app': 6, 'microservices': 7, 'blog_platform': 8,
        'api_service': 9
    }
    
    team_size = int(user_input.get('team_size', 5))
    budget = user_input.get('budget', 'medium').lower()
    timeline = int(user_input.get('timeline', 6))
    scalability = user_input.get('scalability_need', 'medium').lower()
    security = user_input.get('security_level', 'medium').lower()
    project_type = user_input.get('project_type', 'web_app').lower()
    
    return [
        team_size,
        budget_map.get(budget, 2),
        timeline,
        scalability_map.get(scalability, 2),
        security_map.get(security, 2),
        project_type_map.get(project_type, 0)
    ]

def combine_recommendations(results):
    """Combine recommendations from all services"""
    prolog = results.get('prolog', {})
    ml = results.get('ml', {})
    rl = results.get('rl', {})
    
    # Primary recommendation from RL (adaptive agent)
    primary_stack = None
    if rl and 'recommended_stack' in rl:
        primary_stack = rl['recommended_stack']
    elif prolog:
        primary_stack = {
            'backend': prolog.get('backend', 'Flask'),
            'frontend': prolog.get('frontend', 'React'),
            'database': prolog.get('database', 'PostgreSQL'),
            'deployment': prolog.get('deployment', 'Docker')
        }
    else:
        primary_stack = {
            'backend': 'Flask',
            'frontend': 'React',
            'database': 'PostgreSQL',
            'deployment': 'Docker'
        }
    
    # Confidence calculation
    confidence_scores = []
    if prolog and 'confidence' in prolog:
        confidence_scores.append(prolog['confidence'])
    if rl and 'confidence' in rl:
        confidence_scores.append(rl['confidence'])
    if ml and ml.get('classification'):
        conf = ml['classification'].get('confidence', 0.7)
        confidence_scores.append(conf)
    
    overall_confidence = sum(confidence_scores) / len(confidence_scores) if confidence_scores else 0.7
    
    # Build explanation
    explanation_parts = []
    
    if prolog:
        explanation_parts.append(f"**Rule-based Analysis:** {prolog.get('reasoning', 'N/A')}")
    
    if ml and ml.get('classification'):
        ml_preds = ml['classification'].get('predictions', {})
        explanation_parts.append(
            f"**ML Classification:** Backend: {ml_preds.get('backend', 'N/A')}, "
            f"Frontend: {ml_preds.get('frontend', 'N/A')}, "
            f"Database: {ml_preds.get('database', 'N/A')}"
        )
    
    if ml and ml.get('clustering'):
        cluster_info = ml['clustering'].get('cluster_info', {})
        pattern = cluster_info.get('similar_tech_pattern', {})
        if pattern:
            explanation_parts.append(
                f"**Similar Projects:** Cluster {cluster_info.get('cluster', 'N/A')} uses "
                f"{pattern.get('backend', 'N/A')}, {pattern.get('frontend', 'N/A')}"
            )
    
    if ml and ml.get('success_prediction'):
        success = ml['success_prediction'].get('prediction', {})
        explanation_parts.append(
            f"**Success Prediction:** {success.get('rating', 'N/A')} "
            f"({success.get('success_score', 0):.1f}/100)"
        )
    
    if rl:
        explanation_parts.append(
            f"**Adaptive AI Agent:** Confidence {rl.get('confidence', 0)*100:.1f}% "
            f"(Trained on {rl.get('statistics', {}).get('total_episodes', 0)} episodes)"
        )
    
    explanation = "\n\n".join(explanation_parts)
    
    # Alternative recommendations
    alternatives = []
    if ml and ml.get('classification'):
        ml_preds = ml['classification'].get('predictions', {})
        alternatives.append({
            'source': 'ML Classification',
            'stack': {
                'backend': ml_preds.get('backend', 'Flask'),
                'frontend': ml_preds.get('frontend', 'React'),
                'database': ml_preds.get('database', 'PostgreSQL'),
                'deployment': ml_preds.get('deployment', 'Docker')
            }
        })
    
    if prolog and prolog != primary_stack:
        alternatives.append({
            'source': 'Rule-based Logic',
            'stack': {
                'backend': prolog.get('backend', 'Flask'),
                'frontend': prolog.get('frontend', 'React'),
                'database': prolog.get('database', 'PostgreSQL'),
                'deployment': prolog.get('deployment', 'Docker')
            }
        })
    
    return {
        'primary_recommendation': primary_stack,
        'confidence': round(overall_confidence, 3),
        'explanation': explanation,
        'alternatives': alternatives,
        'success_score': ml.get('success_prediction', {}).get('prediction', {}).get('success_score', 70) if ml else 70,
        'reasoning_sources': {
            'prolog': bool(prolog),
            'ml': bool(ml),
            'rl': bool(rl)
        }
    }

if __name__ == '__main__':
    print("Starting Orchestrator Service")
    print(f"Prolog Service: {PROLOG_SERVICE}")
    print(f"ML Service: {ML_SERVICE}")
    print(f"RL Service: {RL_SERVICE}")
    
    app.run(host='0.0.0.0', port=5000, debug=True)
