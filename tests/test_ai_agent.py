"""
Test de l'Agent AI
"""
from django.test import TestCase
from django.contrib.auth import get_user_model
from monitoring.models import AnomalyEvent, FieldPlot, FarmProfile
from monitoring.ai_agent import AgricultureAI


User = get_user_model()

class TestAIAgent(TestCase):
    
    def setUp(self):

        # Créer un utilisateur obligatoire pour FarmProfile
        self.user = User.objects.create_user(
            username="testuser",
            password="password123"
        )

        # Créer une ferme de test (modèle réel)
        self.farm = FarmProfile.objects.create(
            owner=self.user,
            location="Tunis",
            size=10,
            crop_type="Tomatoes"
        )
        
        # Créer un plot de test (modèle réel)
        self.plot = FieldPlot.objects.create(
            farm=self.farm,
            crop_variety="Cherry Tomatoes"
        )
        
        # Créer une anomalie de test
        self.anomaly = AnomalyEvent.objects.create(
            plot=self.plot,
            anomaly_type='soil_moisture_low',
            severity='high',
            model_confidence=0.85
        )
    
    def test_ai_agent_initialization(self):
        """Test que l'agent AI peut s'initialiser"""
        ai = AgricultureAI()
        self.assertIsNotNone(ai)
        self.assertIn('soil_moisture_low', ai.rules)
    
    def test_analyze_anomaly(self):
        """Test l'analyse d'une anomalie"""
        ai = AgricultureAI()
        
        sensor_data = {
            'soil_moisture': 25.0,
            'air_temperature': 30.0,
            'air_humidity': 40.0
        }
        
        result = ai.analyze_anomaly(self.anomaly, sensor_data)
        
        self.assertIn('actions', result)
        self.assertIn('explanation', result)
        self.assertIn('priority', result)
        self.assertEqual(result['anomaly_type'], 'soil_moisture_low')
    
    def test_irrigation_advice(self):
        """Test les conseils d'irrigation"""
        ai = AgricultureAI()
        
        # Humidité très basse
        sensor_data = {'soil_moisture': 20.0}
        advice = ai._get_irrigation_advice(sensor_data)
        self.assertIn("🚨 Irrigation immédiate requise", advice)
        
        # Humidité modérée
        sensor_data = {'soil_moisture': 32.0}
        advice = ai._get_irrigation_advice(sensor_data)
        self.assertIn("⚠️ Besoin d'irrigation modérée", advice)
    
    def test_priority_calculation(self):
        """Test le calcul de priorité"""
        ai = AgricultureAI()

        # Priorité haute
        self.anomaly.severity = 'high'
        priority = ai._calculate_priority(self.anomaly.severity)
        self.assertEqual(priority, 2)

        # Priorité critique
        self.anomaly.severity = 'critical'
        priority = ai._calculate_priority(self.anomaly.severity)
        self.assertEqual(priority, 1)
