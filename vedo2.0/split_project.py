import os

# Create all folders first
folders = [
    'vedo-app',
    'vedo-app/src',
    'vedo-app/src/data',
    'vedo-app/src/contexts',
    'vedo-app/src/router',
    'vedo-app/src/components',
    'vedo-app/src/pages',
    'vedo-app/src/dashboards',
    'vedo-app/src/dashboards/StudentDashboard',
    'vedo-app/src/dashboards/StudentDashboard/tabs',
    'vedo-app/src/dashboards/TeacherDashboard',
    'vedo-app/src/dashboards/TeacherDashboard/tabs',
    'vedo-app/src/dashboards/ManagementDashboard',
    'vedo-app/src/dashboards/ManagementDashboard/tabs',
    'vedo-app/src/dashboards/ParentDashboard',
    'vedo-app/src/dashboards/ParentDashboard/tabs',
]

for f in folders:
    os.makedirs(f'c:/vedo2.0/{f}', exist_ok=True)
print("Created directories.")
