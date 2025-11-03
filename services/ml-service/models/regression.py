from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import pandas as pd
import numpy as np
import joblib
import os

class ProjectSuccessPredictor:
    def __init__(self):
        self.model = LinearRegression()
        self.tech_encoders = {}
        self.is_trained = False
        
    def train(self, data_path):
        """Train regression model to predict project success score"""
        try:
            df = pd.read_csv(data_path)
            
            # Create synthetic success score based on various factors
            # In a real scenario, this would be actual user feedback/ratings
            df = self._create_success_scores(df)
            
            # Encode categorical tech stack choices
            for col in ['backend', 'frontend', 'database', 'deployment']:
                self.tech_encoders[col] = LabelEncoder()
                df[f'{col}_encoded'] = self.tech_encoders[col].fit_transform(df[col])
            
            # Encode other categorical features
            budget_map = {'low': 1, 'medium': 2, 'high': 3}
            scalability_map = {'low': 1, 'medium': 2, 'high': 3}
            security_map = {'low': 1, 'medium': 2, 'high': 3}
            
            df['budget_encoded'] = df['budget'].map(budget_map)
            df['scalability_encoded'] = df['scalability_need'].map(scalability_map)
            df['security_encoded'] = df['security_level'].map(security_map)
            
            # Features for prediction
            feature_cols = ['team_size', 'budget_encoded', 'timeline', 
                           'scalability_encoded', 'security_encoded',
                           'backend_encoded', 'frontend_encoded', 
                           'database_encoded', 'deployment_encoded']
            
            X = df[feature_cols]
            y = df['success_score']
            
            # Train-test split
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.2, random_state=42
            )
            
            # Train model
            self.model.fit(X_train, y_train)
            
            # Calculate metrics
            train_score = self.model.score(X_train, y_train)
            test_score = self.model.score(X_test, y_test)
            
            # Get predictions for RMSE
            y_pred = self.model.predict(X_test)
            rmse = np.sqrt(np.mean((y_test - y_pred) ** 2))
            
            # Save model
            self.save_model()
            self.is_trained = True
            
            return {
                'r2_train': float(train_score),
                'r2_test': float(test_score),
                'rmse': float(rmse),
                'coefficients': {
                    feature: float(coef) 
                    for feature, coef in zip(feature_cols, self.model.coef_)
                }
            }
            
        except Exception as e:
            raise Exception(f"Training error: {str(e)}")
    
    def _create_success_scores(self, df):
        """Create synthetic success scores based on project characteristics"""
        # This simulates project success based on logical assumptions
        scores = []
        
        for _, row in df.iterrows():
            score = 50.0  # Base score
            
            # Budget appropriateness
            budget_map = {'low': 1, 'medium': 2, 'high': 3}
            budget_val = budget_map[row['budget']]
            scalability_map = {'low': 1, 'medium': 2, 'high': 3}
            scalability_val = scalability_map[row['scalability_need']]
            
            # Higher budget for higher scalability needs is good
            if budget_val >= scalability_val:
                score += 15
            else:
                score -= 10
            
            # Team size appropriateness
            if row['team_size'] >= 5 and scalability_val >= 2:
                score += 10
            elif row['team_size'] < 3 and scalability_val == 3:
                score -= 15
            
            # Timeline reasonableness
            if row['timeline'] >= 6:
                score += 10
            elif row['timeline'] <= 2:
                score -= 5
            
            # Tech stack quality (simplified)
            if row['backend'] in ['Django', 'FastAPI', 'Spring Boot']:
                score += 8
            if row['frontend'] in ['React', 'Angular', 'Vue']:
                score += 7
            if row['database'] in ['PostgreSQL', 'MongoDB']:
                score += 8
            if row['deployment'] in ['Docker', 'Kubernetes', 'AWS']:
                score += 7
            
            # Add some random noise
            score += np.random.normal(0, 5)
            
            # Clamp between 0 and 100
            score = max(0, min(100, score))
            scores.append(score)
        
        df['success_score'] = scores
        return df
    
    def predict_success(self, features):
        """Predict project success score"""
        if not self.is_trained:
            self.load_model()
        
        # Reshape for prediction
        features_array = np.array(features).reshape(1, -1)
        
        # Predict
        score = self.model.predict(features_array)[0]
        
        # Clamp between 0 and 100
        score = max(0, min(100, score))
        
        return {
            'success_score': float(score),
            'rating': self._score_to_rating(score),
            'confidence': self._calculate_confidence(score)
        }
    
    def _score_to_rating(self, score):
        """Convert score to rating category"""
        if score >= 80:
            return 'Excellent'
        elif score >= 65:
            return 'Good'
        elif score >= 50:
            return 'Average'
        elif score >= 35:
            return 'Below Average'
        else:
            return 'Poor'
    
    def _calculate_confidence(self, score):
        """Calculate prediction confidence"""
        # Higher confidence for mid-range scores
        distance_from_center = abs(score - 50)
        confidence = 1.0 - (distance_from_center / 100)
        return float(max(0.5, confidence))
    
    def encode_tech_choices(self, backend, frontend, database, deployment):
        """Encode tech stack choices"""
        try:
            encoded = {
                'backend_encoded': int(self.tech_encoders['backend'].transform([backend])[0]),
                'frontend_encoded': int(self.tech_encoders['frontend'].transform([frontend])[0]),
                'database_encoded': int(self.tech_encoders['database'].transform([database])[0]),
                'deployment_encoded': int(self.tech_encoders['deployment'].transform([deployment])[0])
            }
            return encoded
        except Exception as e:
            # Return default values if encoding fails
            return {
                'backend_encoded': 0,
                'frontend_encoded': 0,
                'database_encoded': 0,
                'deployment_encoded': 0
            }
    
    def save_model(self):
        """Save trained model"""
        os.makedirs('trained_models', exist_ok=True)
        joblib.dump(self.model, 'trained_models/regression_model.pkl')
        joblib.dump(self.tech_encoders, 'trained_models/tech_encoders.pkl')
    
    def load_model(self):
        """Load trained model"""
        try:
            self.model = joblib.load('trained_models/regression_model.pkl')
            self.tech_encoders = joblib.load('trained_models/tech_encoders.pkl')
            self.is_trained = True
        except Exception as e:
            raise Exception(f"Error loading regression model: {str(e)}")
