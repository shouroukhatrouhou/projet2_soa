from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class FarmProfile(models.Model):
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="farms",
    )
    location = models.CharField(max_length=255)
    size = models.FloatField(help_text="Farm size in hectares (or chosen unit)")
    crop_type = models.CharField(max_length=100)
    
    class Meta:
        verbose_name = "Farm Profile"
        verbose_name_plural = "Farm Profiles"
        ordering = ["owner_id", "location"]   # Tri par fermier puis région

    def __str__(self):
        return f"{self.crop_type} farm at {self.location} (id={self.id})"


class FieldPlot(models.Model):
    farm = models.ForeignKey(
        FarmProfile,
        on_delete=models.CASCADE,
        related_name="plots",
    )
    crop_variety = models.CharField(max_length=100)
    
    class Meta:
        verbose_name = "Field Plot"
        verbose_name_plural = "Field Plots"
        ordering = ["farm_id", "id"]  # Tri par ferme puis numéro de parcelle
   
    def __str__(self):
        return f"Plot {self.id} - {self.crop_variety} (farm {self.farm_id})"

class SensorReading(models.Model):
    SENSOR_TYPE_CHOICES = [
        ("moisture", "Soil moisture"),
        ("temperature", "Air temperature"),
        ("humidity", "Humidity"),
    ]

    timestamp = models.DateTimeField()
    plot = models.ForeignKey(
        FieldPlot,
        on_delete=models.CASCADE,
        related_name="sensor_readings",
    )
    sensor_type = models.CharField(max_length=20, choices=SENSOR_TYPE_CHOICES)
    value = models.FloatField()
    source = models.CharField(
        max_length=50,
        default="simulator",
        help_text="Source of the data (e.g., simulator)",
    )

    class Meta:
        verbose_name = "Sensor Reading"
        verbose_name_plural = "Sensor Readings"
        ordering = ["-timestamp"]  # plus récent en premier

    def __str__(self):
        return f"{self.sensor_type}={self.value} on plot {self.plot_id} at {self.timestamp}"

class AnomalyEvent(models.Model):
    SEVERITY_CHOICES = [
        ("low", "Low"),
        ("medium", "Medium"),
        ("high", "High"),
    ]

    timestamp = models.DateTimeField(auto_now_add=True)
    plot = models.ForeignKey(
        FieldPlot,
        on_delete=models.CASCADE,
        related_name="anomalies",
    )
    anomaly_type = models.CharField(max_length=100)
    severity = models.CharField(max_length=10, choices=SEVERITY_CHOICES)
    model_confidence = models.FloatField(
        help_text="Confidence score from the ML model (0–1)"
    )

    class Meta:
        verbose_name = "Anomaly Event"
        verbose_name_plural = "Anomaly Events"
        ordering = ["-timestamp"]

    def __str__(self):
        return f"{self.anomaly_type} ({self.severity}) on plot {self.plot_id} at {self.timestamp}"


# Ajouter cette classe à la fin du fichier models.py

class AgentRecommendation(models.Model):
    """
    Recommandation générée par l'Agent AI
    """
    anomaly_event = models.ForeignKey(  # ⭐ Garde le même nom que l'ancien!
        'AnomalyEvent',
        on_delete=models.CASCADE,
        related_name='recommendations'
    )
    title = models.CharField(max_length=200)
    description = models.TextField()
    actions = models.JSONField(
        help_text="Liste des actions recommandées",
        default=list
    )
    priority = models.CharField(
        max_length=20,
        choices=[
            ('critical', 'Critique'),
            ('high', 'Haute'),
            ('medium', 'Moyenne'),
            ('low', 'Basse')
        ],
        default='medium'
    )
    estimated_impact = models.TextField()
    timeline = models.CharField(max_length=50)
    explanation = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=[
            ('pending', 'En attente'),
            ('in_progress', 'En cours'),
            ('completed', 'Terminé'),
            ('ignored', 'Ignoré')
        ],
        default='pending'
    )
    
    def __str__(self):
        try:
            return f"Recommandation pour {self.anomaly_event.plot.name}"
        except:
            return f"Recommandation {self.id}"
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Agent Recommendation"
        verbose_name_plural = "Agent Recommendations"