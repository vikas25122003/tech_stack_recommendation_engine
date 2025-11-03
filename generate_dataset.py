import csv
import random

# Define possible values for each field
project_types = [
    'web_app', 'mobile_api', 'enterprise_app', 'startup_mvp', 'ecommerce',
    'data_dashboard', 'realtime_app', 'microservices', 'blog_platform',
    'api_service', 'social_network', 'iot_platform', 'crm_system',
    'booking_system', 'chat_application', 'analytics_tool', 'content_management',
    'gaming_backend', 'healthcare_app', 'fintech_platform', 'education_portal',
    'inventory_system', 'recommendation_engine', 'streaming_service',
    'marketplace_app', 'weather_api', 'machine_learning_api', 'notification_service',
    'task_manager', 'video_platform'
]

team_sizes = list(range(1, 21))  # 1 to 20
budgets = ['low', 'medium', 'high']
timelines = list(range(1, 25))  # 1 to 24 months
scalability_needs = ['low', 'medium', 'high']
security_levels = ['low', 'medium', 'high']

# Technology recommendations based on project characteristics
def get_backend(project_type, team_size, budget, scalability, security):
    if security == 'high' and team_size > 10:
        return random.choice(['Spring Boot', 'Django'])
    elif project_type in ['api_service', 'microservices', 'machine_learning_api']:
        return random.choice(['FastAPI', 'Flask'])
    elif project_type in ['realtime_app', 'chat_application', 'gaming_backend', 'streaming_service', 'notification_service']:
        return 'Node.js'
    elif budget == 'high' and scalability == 'high':
        return random.choice(['Spring Boot', 'Django', 'FastAPI'])
    elif budget == 'low':
        return random.choice(['Flask', 'FastAPI'])
    else:
        return random.choice(['Django', 'Flask', 'FastAPI', 'Node.js', 'Spring Boot'])

def get_frontend(project_type, team_size, budget):
    if project_type in ['api_service', 'weather_api', 'machine_learning_api']:
        return random.choice(['None', 'React'])
    elif team_size > 10:
        return random.choice(['React', 'Angular'])
    elif budget == 'low':
        return random.choice(['Vue', 'Svelte'])
    else:
        return random.choice(['React', 'Vue', 'Angular', 'Svelte'])

def get_database(project_type, scalability, security, budget):
    if project_type in ['realtime_app', 'chat_application', 'gaming_backend', 'streaming_service']:
        return random.choice(['Redis', 'MongoDB'])
    elif security == 'high' or scalability == 'high':
        return 'PostgreSQL'
    elif budget == 'low':
        return random.choice(['SQLite', 'MySQL'])
    else:
        return random.choice(['PostgreSQL', 'MongoDB', 'MySQL', 'Redis', 'SQLite'])

def get_deployment(scalability, budget, team_size):
    if scalability == 'high' and budget == 'high':
        return random.choice(['Kubernetes', 'AWS'])
    elif budget == 'low':
        return 'Heroku'
    elif team_size > 8:
        return random.choice(['Kubernetes', 'AWS'])
    else:
        return random.choice(['Docker', 'Kubernetes', 'AWS', 'Heroku'])

def get_testing(project_type, backend):
    if backend == 'Spring Boot':
        return 'JUnit'
    elif backend in ['Node.js'] or project_type in ['realtime_app', 'chat_application']:
        return 'Jest'
    elif project_type in ['ecommerce', 'social_network', 'healthcare_app', 'marketplace_app', 'video_platform']:
        return 'Selenium'
    else:
        return random.choice(['PyTest', 'Jest', 'Selenium', 'JUnit'])

# Generate 2000 rows
rows = []
for i in range(2000):
    project_type = random.choice(project_types)
    team_size = random.choice(team_sizes)
    budget = random.choice(budgets)
    timeline = random.choice(timelines)
    scalability = random.choice(scalability_needs)
    security = random.choice(security_levels)
    
    backend = get_backend(project_type, team_size, budget, scalability, security)
    frontend = get_frontend(project_type, team_size, budget)
    database = get_database(project_type, scalability, security, budget)
    deployment = get_deployment(scalability, budget, team_size)
    testing = get_testing(project_type, backend)
    
    rows.append([
        project_type, team_size, budget, timeline, scalability, security,
        backend, frontend, database, deployment, testing
    ])

# Write to CSV
with open('data/sample_projects.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    # Write header
    writer.writerow([
        'project_type', 'team_size', 'budget', 'timeline', 'scalability_need', 
        'security_level', 'backend', 'frontend', 'database', 'deployment', 'testing'
    ])
    # Write data rows
    writer.writerows(rows)

print(f"✓ Successfully generated 2000 rows of training data!")
print(f"✓ File saved to: data/sample_projects.csv")
