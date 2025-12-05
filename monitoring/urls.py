from django.urls import path , include
from django.contrib import admin
from .views import (
    FarmProfileListView,
    FieldPlotListView,
    SensorReadingView,
    AnomalyEventListView,
    AgentRecommendationListView,
)
from .views import AgentRecommendationViewSet
from rest_framework import routers    

router = routers.DefaultRouter()
router.register(r'recommendations', AgentRecommendationViewSet)



urlpatterns = [
    path('', include(router.urls)),
    path("farms/", FarmProfileListView.as_view(), name="farm-list"),
    path("plots/", FieldPlotListView.as_view(), name="plot-list"),
    path("sensor-readings/", SensorReadingView.as_view(), name="sensor-readings"),
    path("anomalies/", AnomalyEventListView.as_view(), name="anomaly-list"),
    path("recommendations/", AgentRecommendationListView.as_view(), name="recommendation-list"),
]