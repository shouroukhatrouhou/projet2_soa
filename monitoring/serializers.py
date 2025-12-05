from rest_framework import serializers
from .models import (
    FarmProfile,
    FieldPlot,
    SensorReading,
    AnomalyEvent,
    AgentRecommendation,
)

from .models import AgentRecommendation


class FarmProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = FarmProfile
        fields = [
            "id",
            "owner",
            "location",
            "size",
            "crop_type",
        ]


class FieldPlotSerializer(serializers.ModelSerializer):
    # on laisse juste l'id de la ferme pour l’instant
    class Meta:
        model = FieldPlot
        fields = [
            "id",
            "farm",
            "crop_variety",
        ]


class SensorReadingSerializer(serializers.ModelSerializer):
    class Meta:
        model = SensorReading
        fields = [
            "id",
            "timestamp",
            "plot",
            "sensor_type",
            "value",
            "source",
        ]


class AnomalyEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnomalyEvent
        fields = [
            "id",
            "timestamp",
            "plot",
            "anomaly_type",
            "severity",
            "model_confidence",
        ]


class AgentRecommendationSerializer(serializers.ModelSerializer):
    class Meta:
        model = AgentRecommendation
        fields = [
            "id",
            "timestamp",
            "anomaly_event",
            "recommended_action",
            "explanation_text",
            "confidence",
        ]


class AgentRecommendationSerializer(serializers.ModelSerializer):
    plot_name = serializers.CharField(
        source='anomaly_event.plot.name',
        read_only=True
    )
    farm_name = serializers.CharField(
        source='anomaly_event.plot.farm.name',
        read_only=True
    )
    anomaly_type = serializers.CharField(
        source='anomaly_event.anomaly_type',
        read_only=True
    )
    
    class Meta:
        model = AgentRecommendation
        fields = [
            'id',
            'anomaly_event',   # ⭐ remplacer anomaly par anomaly_event
            'title',
            'description',
            'actions',
            'priority',
            'estimated_impact',
            'timeline',
            'explanation',
            'plot_name',
            'farm_name',
            'anomaly_type',
            'status',
            'created_at'
        ]
