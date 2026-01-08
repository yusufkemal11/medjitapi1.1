from django.urls import path
from . import views

urlpatterns = [
    path('', views.UrunListCreateView.as_view(), name='urun-list-create'),
    path('<int:pk>/', views.UrunRetrieveUpdateDestroyView.as_view(), name='urun-detail'),
    path('<int:product_id>/suppliers/', views.ProductSupplierListView.as_view(), name='product-suppliers'),
    path('suppliers/', views.SupplierListCreateView.as_view(), name='supplier-list-create'),
    path('suppliers/<int:pk>/', views.SupplierRetrieveUpdateDestroyView.as_view(), name='supplier-detail'),
    path('update-stock/', views.UpdateStockView.as_view(), name='update-stock'),
    
    # Raporlar
    path('reports/stock/', views.StockReportView.as_view(), name='stock-report'),
    path('reports/supplier/', views.SupplierReportView.as_view(), name='supplier-report'),
    
    # Analizler
    path('analytics/stock/', views.StockAnalysisView.as_view(), name='stock-analysis'),
    path('analytics/supplier/', views.SupplierAnalysisView.as_view(), name='supplier-analysis'),
    
    # Grafikler
    path('charts/stock/', views.StockChartView.as_view(), name='stock-chart'),
    path('charts/supplier/', views.SupplierChartView.as_view(), name='supplier-chart'),
]
