from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import pandas as pd
import numpy as np
import joblib
import os

class ProjectClustering:
    def __init__(self, n_clusters=5):
        self.n_clusters = n_clusters
        self.model = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        self.scaler = StandardScaler()
        self.cluster_patterns = {}
        self.is_trained = False
        
    def fit(self, data_path):
        """Fit clustering model on project data"""
        try:
            df = pd.read_csv(data_path)
            
            # Encode features for clustering
            budget_map = {'low': 1, 'medium': 2, 'high': 3}
            scalability_map = {'low': 1, 'medium': 2, 'high': 3}
            security_map = {'low': 1, 'medium': 2, 'high': 3}
            
            df['budget_encoded'] = df['budget'].map(budget_map)
            df['scalability_encoded'] = df['scalability_need'].map(scalability_map)
            df['security_encoded'] = df['security_level'].map(security_map)
            
            # Features for clustering
            features = df[['team_size', 'budget_encoded', 'timeline', 
                          'scalability_encoded', 'security_encoded']]
            
            # Scale features
            features_scaled = self.scaler.fit_transform(features)
            
            # Fit clustering model
            self.model.fit(features_scaled)
            
            # Store cluster patterns (most common tech stack in each cluster)
            df['cluster'] = self.model.labels_
            
            for cluster_id in range(self.n_clusters):
                cluster_data = df[df['cluster'] == cluster_id]
                
                if len(cluster_data) > 0:
                    self.cluster_patterns[cluster_id] = {
                        'backend': cluster_data['backend'].mode()[0] if len(cluster_data['backend'].mode()) > 0 else 'Flask',
                        'frontend': cluster_data['frontend'].mode()[0] if len(cluster_data['frontend'].mode()) > 0 else 'React',
                        'database': cluster_data['database'].mode()[0] if len(cluster_data['database'].mode()) > 0 else 'PostgreSQL',
                        'deployment': cluster_data['deployment'].mode()[0] if len(cluster_data['deployment'].mode()) > 0 else 'Docker',
                        'avg_team_size': float(cluster_data['team_size'].mean()),
                        'avg_timeline': float(cluster_data['timeline'].mean()),
                        'project_count': len(cluster_data)
                    }
            
            # Save model
            self.save_model()
            self.is_trained = True
            
            return {
                'n_clusters': self.n_clusters,
                'cluster_patterns': self.cluster_patterns,
                'inertia': float(self.model.inertia_)
            }
            
        except Exception as e:
            raise Exception(f"Clustering error: {str(e)}")
    
    def find_similar_projects(self, project_features):
        """Find similar projects based on clustering"""
        if not self.is_trained:
            self.load_model()
        
        # Scale features
        features_scaled = self.scaler.transform([project_features])
        
        # Predict cluster
        cluster = self.model.predict(features_scaled)[0]
        
        # Get cluster pattern
        pattern = self.cluster_patterns.get(cluster, {})
        
        # Calculate distance to cluster center
        distances = self.model.transform(features_scaled)
        distance_to_center = float(distances[0][cluster])
        
        return {
            'cluster': int(cluster),
            'similar_tech_pattern': pattern,
            'distance_to_center': distance_to_center,
            'confidence': float(1.0 / (1.0 + distance_to_center))
        }
    
    def get_all_cluster_patterns(self):
        """Get all cluster patterns"""
        return self.cluster_patterns
    
    def save_model(self):
        """Save clustering model"""
        os.makedirs('trained_models', exist_ok=True)
        joblib.dump(self.model, 'trained_models/clustering_model.pkl')
        joblib.dump(self.scaler, 'trained_models/scaler.pkl')
        joblib.dump(self.cluster_patterns, 'trained_models/cluster_patterns.pkl')
    
    def load_model(self):
        """Load clustering model"""
        try:
            self.model = joblib.load('trained_models/clustering_model.pkl')
            self.scaler = joblib.load('trained_models/scaler.pkl')
            self.cluster_patterns = joblib.load('trained_models/cluster_patterns.pkl')
            self.is_trained = True
        except Exception as e:
            raise Exception(f"Error loading clustering model: {str(e)}")
