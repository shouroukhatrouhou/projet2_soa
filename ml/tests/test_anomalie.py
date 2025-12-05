import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import joblib
from django.test import TestCase

# Scénarios d'anomalie
ANOMALY_SCENARIOS = [
    {
        'name': 'Severe Water Deficit',
        'description': 'Prolonged water shortage (2+ days)',
        'values': {'moisture': 25.0, 'temperature': 32.0, 'humidity': 35.0},
        'expected_type': 'soil_moisture_low'
    },
    {
        'name': 'Heat Stress',
        'description': 'Extreme temperature with high humidity',
        'values': {'moisture': 55.0, 'temperature': 38.0, 'humidity': 85.0},
        'expected_type': 'temperature_high'
    },
    {
        'name': 'Water Saturation',
        'description': 'Over-irrigation or heavy rainfall',
        'values': {'moisture': 90.0, 'temperature': 18.0, 'humidity': 95.0},
        'expected_type': 'soil_moisture_high'
    }
]

class AnomalyDetectionTest(TestCase):
    def setUp(self):
        # Chargez le modèle
        model_path = 'models/isolation_forest.pkl'
        self.model = joblib.load(model_path)
    
    def test_anomaly_scenarios(self):
        """Teste les scénarios d'anomalie définis."""
        print("\n🧪 Testing Anomaly Scenarios:")
        print("=" * 50)
        
        for scenario in ANOMALY_SCENARIOS:
            values = scenario['values']
            features = [values['moisture'], values['temperature'], values['humidity']]
            
            prediction = self.model.predict([features])[0]
            is_anomaly = prediction == -1
            
            print(f"\n🔍 Scenario: {scenario['name']}")
            print(f"   Description: {scenario['description']}")
            print(f"   Values: {values}")
            print(f"   Prediction: {'ANOMALY' if is_anomaly else 'Normal'}")
            print(f"   Expected: {scenario['expected_type']}")
            
            # Vérifiez que c'est bien détecté comme anomalie
            self.assertEqual(prediction, -1, 
                           f"Scenario '{scenario['name']}' should be detected as anomaly")
        
        print("\n" + "=" * 50)
        print("✅ All anomaly scenarios tested successfully!")