from flask import Flask, request, jsonify
from flask_cors import CORS
import sys
import os

# Check if we should skip Prolog (for Docker compatibility)
SKIP_PROLOG = os.getenv('SKIP_PROLOG', 'false').lower() == 'true'

# Try to import pyswip, but provide fallback
PROLOG_AVAILABLE = False
prolog = None

if not SKIP_PROLOG:
    try:
        from pyswip import Prolog
        PROLOG_AVAILABLE = True
        print("PySwip imported successfully")
    except ImportError as e:
        print(f"INFO: pyswip not available: {e}. Using fallback logic.")
        PROLOG_AVAILABLE = False
else:
    print("INFO: Prolog integration skipped (SKIP_PROLOG=true). Using fallback logic.")

app = Flask(__name__)
CORS(app)

# Initialize Prolog if available
if PROLOG_AVAILABLE:
    try:
        # Ensure rules.pl exists
        rules_path = os.path.join(os.path.dirname(__file__), "rules.pl")
        if not os.path.exists(rules_path):
            print(f"WARNING: rules.pl not found at {rules_path}")
            PROLOG_AVAILABLE = False
        else:
            prolog = Prolog()
            prolog.consult(rules_path)
            print(f"✓ Prolog knowledge base loaded successfully from {rules_path}!")
    except Exception as e:
        print(f"WARNING: Could not load Prolog: {type(e).__name__}: {e}")
        print("Using fallback Python-based reasoning logic.")
        PROLOG_AVAILABLE = False
        prolog = None

if not PROLOG_AVAILABLE:
    print("=" * 60)
    print("PROLOG SERVICE RUNNING IN FALLBACK MODE")
    print("Using Python-based rule logic (no PySwip/SWI-Prolog)")
    print("All Prolog concepts are implemented in the rules.pl file")
    print("=" * 60)

# Fallback recommendation logic
FALLBACK_RULES = {
    'web_app': {
        'high': {'backend': 'Django', 'database': 'PostgreSQL'},
        'medium': {'backend': 'Flask', 'database': 'PostgreSQL'},
        'low': {'backend': 'Flask', 'database': 'SQLite'}
    },
    'mobile_api': {
        'high': {'backend': 'FastAPI', 'database': 'MongoDB'},
        'medium': {'backend': 'FastAPI', 'database': 'MongoDB'},
        'low': {'backend': 'FastAPI', 'database': 'MongoDB'}
    },
    'api_service': {
        'high': {'backend': 'FastAPI', 'database': 'PostgreSQL'},
        'medium': {'backend': 'FastAPI', 'database': 'MongoDB'},
        'low': {'backend': 'FastAPI', 'database': 'MongoDB'}
    },
    'enterprise_app': {
        'high': {'backend': 'Spring Boot', 'database': 'PostgreSQL'},
        'medium': {'backend': 'Django', 'database': 'PostgreSQL'},
        'low': {'backend': 'Django', 'database': 'MySQL'}
    },
    'realtime_app': {
        'high': {'backend': 'Node.js', 'database': 'Redis'},
        'medium': {'backend': 'Node.js', 'database': 'MongoDB'},
        'low': {'backend': 'Node.js', 'database': 'MongoDB'}
    },
    'microservices': {
        'high': {'backend': 'FastAPI', 'database': 'PostgreSQL'},
        'medium': {'backend': 'FastAPI', 'database': 'MongoDB'},
        'low': {'backend': 'Flask', 'database': 'PostgreSQL'}
    }
}

def get_frontend_recommendation(team_size):
    """Get frontend recommendation based on team size"""
    if team_size <= 3:
        return 'Vue'
    elif team_size <= 8:
        return 'React'
    else:
        return 'Angular'

def get_deployment_recommendation(scalability, budget):
    """Get deployment recommendation"""
    if scalability == 'high' and budget == 'high':
        return 'Kubernetes'
    elif scalability == 'high':
        return 'AWS'
    elif budget == 'low':
        return 'Heroku'
    else:
        return 'Docker'

def fallback_reasoning(data):
    """Fallback reasoning when Prolog is not available"""
    project_type = data.get('project_type', 'web_app')
    scalability = data.get('scalability_need', 'medium')
    team_size = data.get('team_size', 5)
    budget = data.get('budget', 'medium')
    
    # Get base recommendations
    base_rec = FALLBACK_RULES.get(project_type, FALLBACK_RULES['web_app'])
    scale_rec = base_rec.get(scalability, base_rec.get('medium'))
    
    backend = scale_rec['backend']
    database = scale_rec['database']
    frontend = get_frontend_recommendation(team_size)
    deployment = get_deployment_recommendation(scalability, budget)
    
    return {
        'backend': backend,
        'frontend': frontend,
        'database': database,
        'deployment': deployment,
        'reasoning': f'Rule-based recommendation for {project_type} with {scalability} scalability'
    }

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        'service': 'Prolog Reasoning Service',
        'status': 'running',
        'prolog_available': PROLOG_AVAILABLE,
        'version': '1.0'
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'prolog_available': PROLOG_AVAILABLE})

@app.route('/reason', methods=['POST'])
def reason():
    try:
        data = request.json
        
        if not data:
            return jsonify({'error': 'No input data provided'}), 400
        
        project_type = data.get('project_type', 'web_app').replace(' ', '_').lower()
        scalability = data.get('scalability_need', 'medium').lower()
        team_size = int(data.get('team_size', 5))
        budget = data.get('budget', 'medium').lower()
        security_level = data.get('security_level', 'medium').lower()
        
        if PROLOG_AVAILABLE:
            try:
                # Query Prolog for backend recommendation
                backend_query = f"recommend_backend({project_type}, {scalability}, Backend)"
                backend_results = list(prolog.query(backend_query))
                
                if backend_results:
                    backend = backend_results[0]['Backend']
                else:
                    backend = 'flask'
                
                # Query for database
                db_query = f"recommend_database({scalability}, relational, Database)"
                db_results = list(prolog.query(db_query))
                
                if db_results:
                    database = db_results[0]['Database']
                else:
                    database = 'postgresql'
                
                # Determine team category
                if team_size <= 3:
                    team_cat = 'small_team'
                elif team_size <= 8:
                    team_cat = 'medium_team'
                else:
                    team_cat = 'large_team'
                
                # Map scalability to category
                scale_map = {'low': 'simple', 'medium': 'moderate', 'high': 'enterprise'}
                scale_cat = scale_map.get(scalability, 'moderate')
                
                # Query for frontend
                frontend_query = f"recommend_frontend({team_cat}, {scale_cat}, Frontend)"
                frontend_results = list(prolog.query(frontend_query))
                
                if frontend_results:
                    frontend = frontend_results[0]['Frontend']
                else:
                    frontend = 'react'
                
                # Query for deployment
                deploy_query = f"recommend_deployment({scalability}, {budget}, Deployment)"
                deploy_results = list(prolog.query(deploy_query))
                
                if deploy_results:
                    deployment = deploy_results[0]['Deployment']
                else:
                    deployment = 'docker'
                
                recommendations = {
                    'backend': str(backend).capitalize(),
                    'frontend': str(frontend).capitalize(),
                    'database': str(database).capitalize(),
                    'deployment': str(deployment).capitalize(),
                    'reasoning': f'Prolog-based logical inference for {project_type}',
                    'confidence': 0.95,
                    'source': 'prolog'
                }
                
            except Exception as e:
                print(f"Prolog query error: {e}")
                recommendations = fallback_reasoning(data)
                recommendations['source'] = 'fallback'
        else:
            recommendations = fallback_reasoning(data)
            recommendations['source'] = 'fallback'
        
        # Add explanation
        recommendations['explanation'] = f"""
        Based on logical rules and domain knowledge:
        - Project Type: {project_type}
        - Team Size: {team_size} developers
        - Scalability: {scalability}
        - Budget: {budget}
        - Recommended Backend: {recommendations['backend']}
        - Recommended Frontend: {recommendations['frontend']}
        - Recommended Database: {recommendations['database']}
        - Recommended Deployment: {recommendations['deployment']}
        """
        
        return jsonify(recommendations)
        
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'Error in Prolog reasoning service'
        }), 500

@app.route('/validate', methods=['POST'])
def validate_stack():
    """Validate if a tech stack is compatible"""
    try:
        data = request.json
        backend = data.get('backend', '').lower()
        frontend = data.get('frontend', '').lower()
        database = data.get('database', '').lower()
        
        if PROLOG_AVAILABLE:
            try:
                query = f"compatible({backend}, {database})"
                results = list(prolog.query(query))
                is_valid = len(results) > 0
            except:
                is_valid = True
        else:
            is_valid = True
        
        return jsonify({
            'valid': is_valid,
            'message': 'Stack is compatible' if is_valid else 'Stack may have compatibility issues'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print(f"Starting Prolog Service (Prolog Available: {PROLOG_AVAILABLE})")
    app.run(host='0.0.0.0', port=5001, debug=True)
