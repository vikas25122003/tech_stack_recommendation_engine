from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import pandas as pd
import joblib
import os

class TechStackClassifier:
    def __init__(self):
        self.backend_model = DecisionTreeClassifier(max_depth=10, random_state=42)
        self.frontend_model = DecisionTreeClassifier(max_depth=10, random_state=42)
        self.database_model = DecisionTreeClassifier(max_depth=10, random_state=42)
        self.deployment_model = DecisionTreeClassifier(max_depth=10, random_state=42)
        
        self.label_encoders = {}
        self.feature_names = ['team_size', 'budget_encoded', 'timeline', 
                             'scalability_encoded', 'security_encoded', 'project_type_encoded']
        self.is_trained = False
        
    def encode_features(self, df):
        """Encode categorical features"""
        # Budget encoding
        budget_map = {'low': 1, 'medium': 2, 'high': 3}
        df['budget_encoded'] = df['budget'].map(budget_map)
        
        # Scalability encoding
        scalability_map = {'low': 1, 'medium': 2, 'high': 3}
        df['scalability_encoded'] = df['scalability_need'].map(scalability_map)
        
        # Security encoding
        security_map = {'low': 1, 'medium': 2, 'high': 3}
        df['security_encoded'] = df['security_level'].map(security_map)
        
        # Project type encoding
        if 'project_type' not in self.label_encoders:
            self.label_encoders['project_type'] = LabelEncoder()
            df['project_type_encoded'] = self.label_encoders['project_type'].fit_transform(df['project_type'])
        else:
            df['project_type_encoded'] = self.label_encoders['project_type'].transform(df['project_type'])
        
        return df
    
    def train(self, data_path):
        """Train all classification models"""
        try:
            df = pd.read_csv(data_path)
            
            # Encode features
            df = self.encode_features(df)
            
            # Prepare features
            X = df[self.feature_names]
            
            # Train backend model
            y_backend = df['backend']
            X_train, X_test, y_train, y_test = train_test_split(X, y_backend, test_size=0.2, random_state=42)
            self.backend_model.fit(X_train, y_train)
            backend_accuracy = self.backend_model.score(X_test, y_test)
            
            # Train frontend model (handle None/NaN values)
            # Fill None with 'None' string for projects that don't need frontend
            df['frontend'] = df['frontend'].fillna('None')
            y_frontend = df['frontend']
            X_train, X_test, y_train, y_test = train_test_split(X, y_frontend, test_size=0.2, random_state=42)
            self.frontend_model.fit(X_train, y_train)
            frontend_accuracy = self.frontend_model.score(X_test, y_test)
            
            # Train database model
            y_database = df['database']
            X_train, X_test, y_train, y_test = train_test_split(X, y_database, test_size=0.2, random_state=42)
            self.database_model.fit(X_train, y_train)
            database_accuracy = self.database_model.score(X_test, y_test)
            
            # Train deployment model
            y_deployment = df['deployment']
            X_train, X_test, y_train, y_test = train_test_split(X, y_deployment, test_size=0.2, random_state=42)
            self.deployment_model.fit(X_train, y_train)
            deployment_accuracy = self.deployment_model.score(X_test, y_test)
            
            # Save models
            self.save_models()
            self.is_trained = True
            
            return {
                'backend_accuracy': float(backend_accuracy),
                'frontend_accuracy': float(frontend_accuracy),
                'database_accuracy': float(database_accuracy),
                'deployment_accuracy': float(deployment_accuracy),
                'average_accuracy': float((backend_accuracy + frontend_accuracy + 
                                          database_accuracy + deployment_accuracy) / 4)
            }
            
        except Exception as e:
            raise Exception(f"Training error: {str(e)}")
    
    def predict(self, features):
        """Predict tech stack components"""
        if not self.is_trained:
            self.load_models()
        
        # Reshape features for prediction
        features_array = [features]
        
        predictions = {
            'backend': self.backend_model.predict(features_array)[0],
            'frontend': self.frontend_model.predict(features_array)[0],
            'database': self.database_model.predict(features_array)[0],
            'deployment': self.deployment_model.predict(features_array)[0]
        }
        
        # Get confidence scores (probabilities)
        try:
            predictions['backend_confidence'] = float(max(self.backend_model.predict_proba(features_array)[0]))
            predictions['frontend_confidence'] = float(max(self.frontend_model.predict_proba(features_array)[0]))
            predictions['database_confidence'] = float(max(self.database_model.predict_proba(features_array)[0]))
            predictions['deployment_confidence'] = float(max(self.deployment_model.predict_proba(features_array)[0]))
        except:
            pass
        
        return predictions
    
    def save_models(self):
        """Save trained models"""
        os.makedirs('trained_models', exist_ok=True)
        joblib.dump(self.backend_model, 'trained_models/backend_model.pkl')
        joblib.dump(self.frontend_model, 'trained_models/frontend_model.pkl')
        joblib.dump(self.database_model, 'trained_models/database_model.pkl')
        joblib.dump(self.deployment_model, 'trained_models/deployment_model.pkl')
        joblib.dump(self.label_encoders, 'trained_models/label_encoders.pkl')
    
    def load_models(self):
        """Load trained models"""
        try:
            self.backend_model = joblib.load('trained_models/backend_model.pkl')
            self.frontend_model = joblib.load('trained_models/frontend_model.pkl')
            self.database_model = joblib.load('trained_models/database_model.pkl')
            self.deployment_model = joblib.load('trained_models/deployment_model.pkl')
            self.label_encoders = joblib.load('trained_models/label_encoders.pkl')
            self.is_trained = True
        except Exception as e:
            raise Exception(f"Error loading models: {str(e)}")
