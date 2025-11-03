from flask import Flask, request, jsonify
from flask_cors import CORS
from models.classifier import TechStackClassifier
from models.clustering import ProjectClustering
from models.regression import ProjectSuccessPredictor
import os

app = Flask(__name__)
CORS(app)

# Initialize models
classifier = TechStackClassifier()
clusterer = ProjectClustering(n_clusters=5)
regressor = ProjectSuccessPredictor()

# Data path
DATA_PATH = os.environ.get('DATA_PATH', '/data/sample_projects.csv')
if not os.path.exists(DATA_PATH):
    DATA_PATH = '../data/sample_projects.csv'
if not os.path.exists(DATA_PATH):
    DATA_PATH = '../../data/sample_projects.csv'

# Track training status
TRAINING_STATUS = {
    'classifier': False,
    'clusterer': False,
    'regressor': False
}

def encode_input_features(data):
    """Encode input features for ML models"""
    budget_map = {'low': 1, 'medium': 2, 'high': 3}
    scalability_map = {'low': 1, 'medium': 2, 'high': 3}
    security_map = {'low': 1, 'medium': 2, 'high': 3}
    project_type_map = {
        'web_app': 0, 'mobile_api': 1, 'enterprise_app': 2, 
        'startup_mvp': 3, 'ecommerce': 4, 'data_dashboard': 5,
        'realtime_app': 6, 'microservices': 7, 'blog_platform': 8,
        'api_service': 9
    }
    
    team_size = int(data.get('team_size', 5))
    budget = data.get('budget', 'medium').lower()
    timeline = int(data.get('timeline', 6))
    scalability = data.get('scalability_need', 'medium').lower()
    security = data.get('security_level', 'medium').lower()
    project_type = data.get('project_type', 'web_app').lower()
    
    features = [
        team_size,
        budget_map.get(budget, 2),
        timeline,
        scalability_map.get(scalability, 2),
        security_map.get(security, 2),
        project_type_map.get(project_type, 0)
    ]
    
    # For clustering (without project type)
    clustering_features = [
        team_size,
        budget_map.get(budget, 2),
        timeline,
        scalability_map.get(scalability, 2),
        security_map.get(security, 2)
    ]
    
    return features, clustering_features

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        'service': 'Machine Learning Service',
        'status': 'running',
        'models': {
            'classifier': 'Decision Tree',
            'clustering': 'K-Means',
            'regression': 'Linear Regression'
        },
        'training_status': TRAINING_STATUS,
        'version': '1.0'
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'healthy',
        'training_status': TRAINING_STATUS
    })

@app.route('/train', methods=['POST'])
def train_models():
    """Train all ML models"""
    try:
        data = request.json or {}
        data_path = data.get('data_path', DATA_PATH)
        
        if not os.path.exists(data_path):
            return jsonify({
                'error': f'Data file not found: {data_path}',
                'message': 'Please ensure sample_projects.csv exists'
            }), 400
        
        results = {}
        
        # Train classifier
        try:
            classifier_results = classifier.train(data_path)
            results['classifier'] = classifier_results
            TRAINING_STATUS['classifier'] = True
        except Exception as e:
            results['classifier'] = {'error': str(e)}
        
        # Train clusterer
        try:
            clusterer_results = clusterer.fit(data_path)
            results['clusterer'] = clusterer_results
            TRAINING_STATUS['clusterer'] = True
        except Exception as e:
            results['clusterer'] = {'error': str(e)}
        
        # Train regressor
        try:
            regressor_results = regressor.train(data_path)
            results['regressor'] = regressor_results
            TRAINING_STATUS['regressor'] = True
        except Exception as e:
            results['regressor'] = {'error': str(e)}
        
        return jsonify({
            'status': 'training_complete',
            'results': results,
            'training_status': TRAINING_STATUS
        })
        
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'Error during model training'
        }), 500

@app.route('/classify', methods=['POST'])
def classify():
    """Classify tech stack using Decision Tree"""
    try:
        data = request.json
        
        if not data:
            return jsonify({'error': 'No input data provided'}), 400
        
        # Encode features
        features, _ = encode_input_features(data)
        
        # Make prediction
        try:
            predictions = classifier.predict(features)
            
            return jsonify({
                'predictions': predictions,
                'model': 'Decision Tree Classifier',
                'confidence': predictions.get('backend_confidence', 0.8)
            })
        except Exception as e:
            # If model not trained, return error
            return jsonify({
                'error': 'Model not trained',
                'message': 'Please train the model first using /train endpoint',
                'details': str(e)
            }), 400
        
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'Error in classification'
        }), 500

@app.route('/cluster', methods=['POST'])
def cluster():
    """Find similar projects using K-Means clustering"""
    try:
        data = request.json
        
        if not data:
            return jsonify({'error': 'No input data provided'}), 400
        
        # Encode features
        _, clustering_features = encode_input_features(data)
        
        # Find similar projects
        try:
            result = clusterer.find_similar_projects(clustering_features)
            
            return jsonify({
                'cluster_info': result,
                'model': 'K-Means Clustering',
                'n_clusters': clusterer.n_clusters
            })
        except Exception as e:
            return jsonify({
                'error': 'Model not trained',
                'message': 'Please train the model first using /train endpoint',
                'details': str(e)
            }), 400
        
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'Error in clustering'
        }), 500

@app.route('/predict_success', methods=['POST'])
def predict_success():
    """Predict project success using Linear Regression"""
    try:
        data = request.json
        
        if not data:
            return jsonify({'error': 'No input data provided'}), 400
        
        # Encode features
        features, _ = encode_input_features(data)
        
        # Get tech stack recommendations from other models
        backend = data.get('recommended_backend', 'Flask')
        frontend = data.get('recommended_frontend', 'React')
        database = data.get('recommended_database', 'PostgreSQL')
        deployment = data.get('recommended_deployment', 'Docker')
        
        # Encode tech choices
        try:
            tech_encoded = regressor.encode_tech_choices(backend, frontend, database, deployment)
        except:
            tech_encoded = {
                'backend_encoded': 0,
                'frontend_encoded': 0,
                'database_encoded': 0,
                'deployment_encoded': 0
            }
        
        # Combine features
        all_features = features[:5] + [
            tech_encoded['backend_encoded'],
            tech_encoded['frontend_encoded'],
            tech_encoded['database_encoded'],
            tech_encoded['deployment_encoded']
        ]
        
        # Make prediction
        try:
            result = regressor.predict_success(all_features)
            
            return jsonify({
                'prediction': result,
                'model': 'Linear Regression',
                'tech_stack_analyzed': {
                    'backend': backend,
                    'frontend': frontend,
                    'database': database,
                    'deployment': deployment
                }
            })
        except Exception as e:
            return jsonify({
                'error': 'Model not trained',
                'message': 'Please train the model first using /train endpoint',
                'details': str(e)
            }), 400
        
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'Error in success prediction'
        }), 500

@app.route('/cluster_patterns', methods=['GET'])
def get_cluster_patterns():
    """Get all cluster patterns"""
    try:
        patterns = clusterer.get_all_cluster_patterns()
        return jsonify({
            'patterns': patterns,
            'n_clusters': len(patterns)
        })
    except Exception as e:
        return jsonify({
            'error': 'Clustering model not trained',
            'message': 'Please train the model first'
        }), 400

if __name__ == '__main__':
    print(f"Starting ML Service")
    print(f"Data path: {DATA_PATH}")
    
    # Try to auto-train if data exists
    if os.path.exists(DATA_PATH):
        print("Auto-training models...")
        try:
            classifier.train(DATA_PATH)
            TRAINING_STATUS['classifier'] = True
            print("✓ Classifier trained")
        except Exception as e:
            print(f"✗ Classifier training failed: {e}")
        
        try:
            clusterer.fit(DATA_PATH)
            TRAINING_STATUS['clusterer'] = True
            print("✓ Clusterer trained")
        except Exception as e:
            print(f"✗ Clusterer training failed: {e}")
        
        try:
            regressor.train(DATA_PATH)
            TRAINING_STATUS['regressor'] = True
            print("✓ Regressor trained")
        except Exception as e:
            print(f"✗ Regressor training failed: {e}")
    else:
        print(f"Warning: Data file not found at {DATA_PATH}")
    
    app.run(host='0.0.0.0', port=5002, debug=True)
