"""
Agent AI Intelligent pour les Recommandations Agricoles
Analyse les anomalies et génère des conseils personnalisés
"""

class AgricultureAI:
    """
    Agent AI qui génère des recommandations basées sur:
    1. Les règles métier
    2. Les données historiques
    3. Le type d'anomalie
    """
    
    def __init__(self):
        # Règles métier pour chaque type d'anomalie
        self.rules = {
            'soil_moisture_low': {
                'triggers': ['irrigation_needed', 'water_deficit'],
                'recommendations': self._get_irrigation_advice,
                'explanations': self._get_moisture_explanation
            },
            'soil_moisture_high': {
                'triggers': ['over_irrigation', 'rainfall_excess'],
                'recommendations': self._get_drainage_advice,
                'explanations': self._get_drainage_explanation
            },
            'temperature_high': {
                'triggers': ['heat_stress', 'high_temperature'],
                'recommendations': self._get_cooling_advice,
                'explanations': self._get_temperature_explanation
            },
            'temperature_low': {
                'triggers': ['frost_risk', 'low_temperature'],
                'recommendations': self._get_protection_advice,
                'explanations': self._get_frost_explanation
            },
            'humidity_high': {
                'triggers': ['fungus_risk', 'high_humidity'],
                'recommendations': self._get_ventilation_advice,
                'explanations': self._get_humidity_explanation
            }
        }
    
    def analyze_anomaly(self, anomaly_event, sensor_data):
        """
        Analyse une anomalie et génère une recommandation
        
        Args:
            anomaly_event: L'objet AnomalyEvent détecté
            sensor_data: Les données du capteur associées
        Returns:
            dict: Recommandation avec conseils
        """
        anomaly_type = anomaly_event.anomaly_type
        
        # Vérifier si l'anomalie correspond à une règle connue
        if anomaly_type not in self.rules:
            return self._generate_default_recommendation(anomaly_event)
        
        # Appliquer les règles métier
        rule = self.rules[anomaly_type]
        
        # Générer la recommandation
        recommendation = {
            'anomaly_id': anomaly_event.id,
            'plot_id': anomaly_event.plot.id,
            'anomaly_type': anomaly_type,
            'severity': anomaly_event.severity,
            'detected_at': anomaly_event.timestamp,
            'actions': rule['recommendations'](sensor_data),
            'explanation': rule['explanations'](sensor_data),
            'priority': self._calculate_priority(anomaly_event.severity),
            'estimated_impact': self._estimate_impact(anomaly_type, sensor_data),
            'timeline': self._get_action_timeline(anomaly_type)
        }
        
        return recommendation
    
    # ----------------- Méthodes de conseils -----------------
    def _get_irrigation_advice(self, sensor_data):
        moisture = sensor_data.get('soil_moisture', 0)
        if moisture < 25:
            return [
                "🚨 Irrigation immédiate requise",
                "Arroser pendant 30 minutes maintenant",
                "Vérifier les canalisations d'eau",
                "Programmer une irrigation supplémentaire demain matin"
            ]
        elif moisture < 35:
            return [
                "⚠️ Besoin d'irrigation modérée",
                "Arroser pendant 20 minutes dans l'heure",
                "Vérifier l'humidité dans 2 heures",
                "Ajuster le programme d'irrigation"
            ]
        else:
            return [
                "💧 Irrigation légère recommandée",
                "Arroser pendant 10-15 minutes",
                "Surveiller l'évolution de l'humidité"
            ]
    
    def _get_drainage_advice(self, sensor_data):
        return [
            "🚨 Arrêter l'irrigation immédiatement",
            "Activer le système de drainage",
            "Vérifier l'écoulement des eaux",
            "Éviter le piétinement de la zone"
        ]
    
    def _get_cooling_advice(self, sensor_data):
        temp = sensor_data.get('air_temperature', 0)
        if temp > 35:
            return [
                "🌡️ Activation de l'ombrage d'urgence",
                "Pulvérisation d'eau fine sur les cultures",
                "Augmenter la ventilation",
                "Surveiller les signes de stress thermique"
            ]
        else:
            return [
                "⚠️ Température élevée détectée",
                "Prévoir un ombrage partiel",
                "Vérifier l'humidité du sol",
                "Éviter les travaux aux heures chaudes"
            ]
    
    def _get_protection_advice(self, sensor_data):
        temp = sensor_data.get('air_temperature', 0)
        if temp < 5:
            return [
                "❄️ Protéger les cultures avec des voiles anti-gel",
                "Activer le chauffage des serres si disponible",
                "Irriguer légèrement pour protéger les racines",
                "Surveiller la température toutes les heures"
            ]
        elif temp < 10:
            return [
                "⚠️ Risque de gel modéré",
                "Couvrir les jeunes plants",
                "Éviter de semer de nouvelles cultures sensibles",
                "Préparer les protections d'urgence"
            ]
        else:
            return [
                "🌡️ Température basse mais acceptable",
                "Surveiller les prévisions météo",
                "Aucune action immédiate nécessaire"
            ]
    
    def _get_ventilation_advice(self, sensor_data):
        humidity = sensor_data.get('air_humidity', 0)
        if humidity > 80:
            return [
                "💨 Activer la ventilation maximale",
                "Éviter l'arrosage excessif",
                "Surveiller les signes de moisissure",
                "Aérer les serres ou tunnels"
            ]
        else:
            return [
                "🌬️ Humidité élevée détectée",
                "Surveiller les plantes et les prévisions météo",
                "Vérifier la circulation de l'air"
            ]
    
    # ----------------- Méthodes d'explications -----------------
    def _get_moisture_explanation(self, sensor_data):
        moisture = sensor_data.get('soil_moisture', 0)
        return f"""
📊 **Analyse de l'humidité du sol:**
- Niveau actuel: {moisture}%
- Plage optimale: 40-70%
- Risque: Stress hydrique pour les plantes
- Impact: Réduction de la croissance et du rendement
- Cause probable: Manque de pluie ou irrigation insuffisante
"""
    
    def _get_drainage_explanation(self, sensor_data):
        moisture = sensor_data.get('soil_moisture', 0)
        return f"""
💧 **Analyse de l'humidité du sol:**
- Niveau actuel: {moisture}%
- Plage optimale: 40-70%
- Risque: Trop d'eau peut provoquer pourriture des racines
- Impact: Diminution de la croissance et du rendement
- Cause probable: Sur-irrigation ou fortes pluies
"""
    
    def _get_temperature_explanation(self, sensor_data):
        temp = sensor_data.get('air_temperature', 0)
        return f"""
🌡️ **Analyse de température:**
- Température actuelle: {temp}°C
- Plage optimale: 20-28°C
- Risque: Stress thermique des cultures
- Impact: Photosynthèse réduite
- Cause probable: Vague de chaleur ou ventilation insuffisante
"""
    
    def _get_frost_explanation(self, sensor_data):
        temp = sensor_data.get('air_temperature', 0)
        return f"""
❄️ **Analyse du risque de gel:**
- Température actuelle: {temp}°C
- Plage optimale: 5-15°C
- Risque: Gel possible pour les jeunes plantes
- Impact: Dégâts aux feuilles et fruits, pertes de rendement
- Cause probable: Basse température nocturne
"""
    
    def _get_humidity_explanation(self, sensor_data):
        humidity = sensor_data.get('air_humidity', 0)
        return f"""
💦 **Analyse de l'humidité de l'air:**
- Humidité actuelle: {humidity}%
- Plage optimale: 40-70%
- Risque: Maladies fongiques
- Impact: Réduction du rendement et de la qualité
- Cause probable: Ventilation insuffisante ou forte humidité
"""

    # ----------------- Méthodes utilitaires -----------------
    def _calculate_priority(self, severity):
        priorities = {
            'critical': 1,
            'high': 2,
            'medium': 3,
            'low': 4
        }
        return priorities.get(severity, 3)
    
    def _estimate_impact(self, anomaly_type, sensor_data):
        impacts = {
            'soil_moisture_low': "Réduction de rendement jusqu'à 30%",
            'soil_moisture_high': "Risque de pourriture des racines",
            'temperature_high': "Stress thermique - croissance ralentie",
            'temperature_low': "Risque de gel - pertes possibles",
            'humidity_high': "Développement de maladies fongiques"
        }
        return impacts.get(anomaly_type, "Impact à évaluer")
    
    def _get_action_timeline(self, anomaly_type):
        mapping = {
            'soil_moisture_low': 'immediate',
            'soil_moisture_high': 'short_term',
            'temperature_high': 'short_term',
            'temperature_low': 'short_term',
            'humidity_high': 'medium_term'
        }
        timeline_key = mapping.get(anomaly_type, 'medium_term')
        timelines = {
            'immediate': "Dans l'heure",
            'short_term': "Dans les 24 heures",
            'medium_term': "Cette semaine",
            'long_term': "Planification saisonnière"
        }
        return timelines[timeline_key]
    
    def _generate_default_recommendation(self, anomaly_event):
        return {
            'anomaly_id': anomaly_event.id,
            'plot_id': anomaly_event.plot.id,
            'anomaly_type': anomaly_event.anomaly_type,
            'severity': anomaly_event.severity,
            'actions': [
                "⚠️ Anomalie non spécifique détectée",
                "Vérifier manuellement les capteurs",
                "Contrôler l'état des cultures",
                "Consulter l'historique des données"
            ],
            'explanation': "L'IA a détecté un comportement anormal nécessitant une investigation.",
            'priority': 3,
            'estimated_impact': "À déterminer après inspection",
            'timeline': "Dans les 24 heures"
        }
