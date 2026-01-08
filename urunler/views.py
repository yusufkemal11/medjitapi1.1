from rest_framework import generics
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.db import models
from django.db.models import Sum, Count, Avg, Max, Min, Q
from django.utils import timezone
from datetime import timedelta
from decimal import Decimal
from .models import Urun, Supplier
from .serializers import UrunSerializer, SupplierSerializer


class UrunListCreateView(generics.ListCreateAPIView):
    """
    Ürünleri listeleme ve yeni ürün ekleme endpoint'i
    GET: Tüm ürünleri listeler
    POST: Yeni ürün ekler
    """
    queryset = Urun.objects.all()
    serializer_class = UrunSerializer

    def get(self, request, *args, **kwargs):
        """Tüm ürünleri listeler"""
        urunler = self.get_queryset()
        serializer = self.get_serializer(urunler, many=True)
        return Response({
            'success': True,
            'message': 'Ürünler başarıyla listelendi',
            'data': serializer.data
        }, status=status.HTTP_200_OK)

    def post(self, request, *args, **kwargs):
        """Yeni ürün ekler"""
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'success': True,
                'message': 'Ürün başarıyla eklendi',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response({
            'success': False,
            'message': 'Ürün eklenirken hata oluştu',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class UrunRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    """
    Ürün detay, güncelleme ve silme endpoint'i
    GET: Ürün detayını getirir
    PUT: Ürünü tamamen günceller
    PATCH: Ürünü kısmen günceller
    DELETE: Ürünü siler
    """
    queryset = Urun.objects.all()
    serializer_class = UrunSerializer

    def get(self, request, *args, **kwargs):
        """Ürün detayını getirir"""
        urun = self.get_object()
        serializer = self.get_serializer(urun)
        return Response({
            'success': True,
            'message': 'Ürün detayı başarıyla getirildi',
            'data': serializer.data
        }, status=status.HTTP_200_OK)

    def put(self, request, *args, **kwargs):
        """Ürünü tamamen günceller"""
        urun = self.get_object()
        serializer = self.get_serializer(urun, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'success': True,
                'message': 'Ürün başarıyla güncellendi',
                'data': serializer.data
            }, status=status.HTTP_200_OK)
        return Response({
            'success': False,
            'message': 'Ürün güncellenirken hata oluştu',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, *args, **kwargs):
        """Ürünü kısmen günceller"""
        urun = self.get_object()
        serializer = self.get_serializer(urun, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'success': True,
                'message': 'Ürün başarıyla güncellendi',
                'data': serializer.data
            }, status=status.HTTP_200_OK)
        return Response({
            'success': False,
            'message': 'Ürün güncellenirken hata oluştu',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, *args, **kwargs):
        """Ürünü siler"""
        urun = self.get_object()
        urun.delete()
        return Response({
            'success': True,
            'message': 'Ürün başarıyla silindi'
        }, status=status.HTTP_200_OK)


class SupplierListCreateView(generics.ListCreateAPIView):
    """
    Supplier'ları listeleme ve yeni supplier ekleme endpoint'i
    GET: Belirli bir ürünün supplier'larını listeler (product_id query parameter gereklidir)
    POST: Yeni supplier ekler
    """
    serializer_class = SupplierSerializer

    def get_queryset(self):
        queryset = Supplier.objects.all()
        product_id = self.request.query_params.get('product_id')
        if product_id:
            queryset = queryset.filter(urun_id=product_id)
        return queryset

    def get(self, request, *args, **kwargs):
        """Belirli bir ürünün supplier'larını listeler"""
        product_id = request.query_params.get('product_id')
        if not product_id:
            return Response({
                'success': False,
                'message': 'product_id query parameter is required'
            }, status=status.HTTP_400_BAD_REQUEST)

        suppliers = self.get_queryset()
        serializer = self.get_serializer(suppliers, many=True)
        return Response({
            'success': True,
            'message': f'Suppliers for product {product_id} listed successfully',
            'data': serializer.data
        }, status=status.HTTP_200_OK)

    def post(self, request, *args, **kwargs):
        """Yeni supplier ekler"""
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'success': True,
                'message': 'Supplier başarıyla eklendi',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response({
            'success': False,
            'message': 'Supplier eklenirken hata oluştu',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class SupplierRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    """
    Supplier detay, güncelleme ve silme endpoint'i
    GET: Supplier detayını getirir
    PUT: Supplier'ı tamamen günceller
    PATCH: Supplier'ı kısmen günceller
    DELETE: Supplier'ı siler
    """
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer

    def get(self, request, *args, **kwargs):
        """Supplier detayını getirir"""
        supplier = self.get_object()
        serializer = self.get_serializer(supplier)
        return Response({
            'success': True,
            'message': 'Supplier detayı başarıyla getirildi',
            'data': serializer.data
        }, status=status.HTTP_200_OK)

    def put(self, request, *args, **kwargs):
        """Supplier'ı tamamen günceller"""
        supplier = self.get_object()
        serializer = self.get_serializer(supplier, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'success': True,
                'message': 'Supplier başarıyla güncellendi',
                'data': serializer.data
            }, status=status.HTTP_200_OK)
        return Response({
            'success': False,
            'message': 'Supplier güncellenirken hata oluştu',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, *args, **kwargs):
        """Supplier'ı kısmen günceller"""
        supplier = self.get_object()
        serializer = self.get_serializer(supplier, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'success': True,
                'message': 'Supplier başarıyla güncellendi',
                'data': serializer.data
            }, status=status.HTTP_200_OK)
        return Response({
            'success': False,
            'message': 'Supplier güncellenirken hata oluştu',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, *args, **kwargs):
        """Supplier'ı siler"""
        supplier = self.get_object()
        supplier.delete()
        return Response({
            'success': True,
            'message': 'Supplier başarıyla silindi'
        }, status=status.HTTP_200_OK)


class ProductSupplierListView(generics.ListAPIView):
    """
    Belirli bir ürünün tedarikçilerini listeler
    GET: Ürüne ait tüm tedarikçileri listeler
    """
    serializer_class = SupplierSerializer

    def get_queryset(self):
        product_id = self.kwargs['product_id']
        return Supplier.objects.filter(urun_id=product_id)

    def get(self, request, *args, **kwargs):
        """Belirli bir ürünün tedarikçilerini listeler"""
        product_id = self.kwargs['product_id']

        # Check if product exists
        try:
            product = Urun.objects.get(id=product_id)
        except Urun.DoesNotExist:
            return Response({
                'success': False,
                'message': f'Product with id {product_id} not found'
            }, status=status.HTTP_404_NOT_FOUND)

        suppliers = self.get_queryset()
        serializer = self.get_serializer(suppliers, many=True)
        return Response({
            'success': True,
            'message': f'Product {product_id} suppliers listed successfully',
            'data': serializer.data
        }, status=status.HTTP_200_OK)


class UpdateStockView(generics.GenericAPIView):
    """
    Stok güncelleme endpoint'i
    POST: Belirtilen ürünün tedarikçi stoklarını günceller
    """

    def post(self, request, *args, **kwargs):
        print(request.data)
        """Ürün stoklarını günceller"""
        product_id = request.data.get('product_id')
        stock_updates = request.data.get('stock_updates', [])

        if not product_id:
            return Response({
                'success': False,
                'message': 'product_id is required'
            }, status=status.HTTP_400_BAD_REQUEST)

        if not stock_updates:
            return Response({
                'success': False,
                'message': 'stock_updates is required and cannot be empty'
            }, status=status.HTTP_400_BAD_REQUEST)

        try:
            product = Urun.objects.get(id=product_id)
        except Urun.DoesNotExist:
            return Response({
                'success': False,
                'message': f'Product with id {product_id} not found'
            }, status=status.HTTP_404_NOT_FOUND)

        total_added = 0

        for update in stock_updates:
            supplier_id = update.get('supplier_id')
            quantity = update.get('quantity')

            if not supplier_id or quantity is None:
                return Response({
                    'success': False,
                    'message': 'Each stock_update must have supplier_id and quantity'
                }, status=status.HTTP_400_BAD_REQUEST)

            if quantity < 0:
                return Response({
                    'success': False,
                    'message': 'Quantity cannot be negative'
                }, status=status.HTTP_400_BAD_REQUEST)

            try:
                supplier = Supplier.objects.get(id=supplier_id, urun=product)
            except Supplier.DoesNotExist:
                return Response({
                    'success': False,
                    'message': f'Supplier with id {supplier_id} not found for this product'
                }, status=status.HTTP_404_NOT_FOUND)

            # Check if supplier has enough stock
            if quantity > supplier.miktar:
                return Response({
                    'success': False,
                    'message': f'Supplier {supplier.name} has only {supplier.miktar} items available, requested {quantity}'
                }, status=status.HTTP_400_BAD_REQUEST)

            # Update supplier's quantity (subtract from available stock)
            supplier.miktar -= quantity
            supplier.save()
            total_added += quantity

        # Update product's total quantity by adding the added stock to the current quantity
        # Ürünün miktarı = başlangıç miktarı + supplier'lardan eklenen miktarların toplamı
        product.miktar += total_added
        product.save()

        # Serialize the updated product
        serializer = UrunSerializer(product)

        return Response({
            'success': True,
            'message': f'Stock updated successfully. Added {total_added} items.',
            'data': serializer.data
        }, status=status.HTTP_200_OK)


# ==================== RAPORLAR ====================

class StockReportView(generics.GenericAPIView):
    """
    Stok Raporu endpoint'i
    GET: Tüm ürünlerin stok durumu raporunu getirir
    """
    
    def get(self, request, *args, **kwargs):
        """Stok raporunu oluşturur"""
        urunler = Urun.objects.all()
        
        # Toplam istatistikler
        total_products = urunler.count()
        total_stock = urunler.aggregate(total=Sum('miktar'))['total'] or 0
        total_value = sum([urun.miktar * urun.fiyat for urun in urunler])
        avg_stock = urunler.aggregate(avg=Avg('miktar'))['avg'] or 0
        
        # Stok seviyelerine göre kategoriler
        low_stock = urunler.filter(miktar__lt=10).count()
        medium_stock = urunler.filter(miktar__gte=10, miktar__lt=50).count()
        high_stock = urunler.filter(miktar__gte=50).count()
        
        # Ürün detayları
        product_details = []
        for urun in urunler:
            supplier_count = urun.suppliers.count()
            total_supplier_stock = urun.suppliers.aggregate(total=Sum('miktar'))['total'] or 0
            
            product_details.append({
                'id': urun.id,
                'ad': urun.ad,
                'miktar': urun.miktar,
                'fiyat': float(urun.fiyat),
                'toplam_deger': float(urun.miktar * urun.fiyat),
                'tedarikci_sayisi': supplier_count,
                'tedarikci_toplam_stok': total_supplier_stock,
                'olusturma_tarihi': urun.olusturma_tarihi.isoformat(),
                'guncelleme_tarihi': urun.guncelleme_tarihi.isoformat(),
            })
        
        return Response({
            'success': True,
            'message': 'Stok raporu başarıyla oluşturuldu',
            'data': {
                'ozet': {
                    'toplam_urun_sayisi': total_products,
                    'toplam_stok_miktari': total_stock,
                    'toplam_stok_degeri': float(total_value),
                    'ortalama_stok_miktari': round(float(avg_stock), 2),
                    'dusuk_stok_urun_sayisi': low_stock,
                    'orta_stok_urun_sayisi': medium_stock,
                    'yuksek_stok_urun_sayisi': high_stock,
                },
                'urun_detaylari': product_details,
                'rapor_tarihi': timezone.now().isoformat(),
            }
        }, status=status.HTTP_200_OK)


class SupplierReportView(generics.GenericAPIView):
    """
    Tedarikçi Raporu endpoint'i
    GET: Tüm tedarikçilerin performans raporunu getirir
    """
    
    def get(self, request, *args, **kwargs):
        """Tedarikçi raporunu oluşturur"""
        suppliers = Supplier.objects.all()
        
        # Toplam istatistikler
        total_suppliers = suppliers.count()
        total_available_stock = suppliers.aggregate(total=Sum('miktar'))['total'] or 0
        avg_lead_time = suppliers.aggregate(avg=Avg('lead_time'))['avg'] or 0
        avg_cost = suppliers.aggregate(avg=Avg('cost'))['avg'] or 0
        
        # Kalite bazında dağılım
        quality_distribution = suppliers.values('quality').annotate(
            count=Count('id'),
            total_stock=Sum('miktar')
        ).order_by('-count')
        
        # Tedarikçi detayları
        supplier_details = []
        for supplier in suppliers:
            supplier_details.append({
                'id': supplier.id,
                'name': supplier.name,
                'quality': supplier.quality,
                'lead_time': supplier.lead_time,
                'miktar': supplier.miktar,
                'cost': float(supplier.cost),
                'urun_id': supplier.urun.id,
                'urun_adi': supplier.urun.ad,
                'olusturma_tarihi': supplier.olusturma_tarihi.isoformat(),
            })
        
        return Response({
            'success': True,
            'message': 'Tedarikçi raporu başarıyla oluşturuldu',
            'data': {
                'ozet': {
                    'toplam_tedarikci_sayisi': total_suppliers,
                    'toplam_mevcut_stok': total_available_stock,
                    'ortalama_teslimat_suresi': round(float(avg_lead_time), 2),
                    'ortalama_maliyet': round(float(avg_cost), 2),
                },
                'kalite_dagilimi': list(quality_distribution),
                'tedarikci_detaylari': supplier_details,
                'rapor_tarihi': timezone.now().isoformat(),
            }
        }, status=status.HTTP_200_OK)


# ==================== ANALİZLER ====================

class StockAnalysisView(generics.GenericAPIView):
    """
    Stok Analizi endpoint'i
    GET: Ürün stokları hakkında detaylı analiz getirir
    """
    
    def get(self, request, *args, **kwargs):
        """Stok analizini oluşturur"""
        urunler = Urun.objects.all()
        
        # En yüksek stoklu ürünler
        top_products_by_stock = urunler.order_by('-miktar')[:5]
        top_stock_products = [{
            'id': urun.id,
            'ad': urun.ad,
            'miktar': urun.miktar,
            'fiyat': float(urun.fiyat),
            'toplam_deger': float(urun.miktar * urun.fiyat),
        } for urun in top_products_by_stock]
        
        # En değerli ürünler (miktar * fiyat)
        top_products_by_value = sorted(
            urunler,
            key=lambda u: u.miktar * u.fiyat,
            reverse=True
        )[:5]
        top_value_products = [{
            'id': urun.id,
            'ad': urun.ad,
            'miktar': urun.miktar,
            'fiyat': float(urun.fiyat),
            'toplam_deger': float(urun.miktar * urun.fiyat),
        } for urun in top_products_by_value]
        
        # En düşük stoklu ürünler (stok uyarısı)
        low_stock_products = urunler.filter(miktar__lt=10).order_by('miktar')[:5]
        low_stock_list = [{
            'id': urun.id,
            'ad': urun.ad,
            'miktar': urun.miktar,
            'fiyat': float(urun.fiyat),
            'durum': 'Düşük Stok' if urun.miktar < 5 else 'Dikkat',
        } for urun in low_stock_products]
        
        # Ürün başına ortalama tedarikçi sayısı
        products_with_suppliers = urunler.annotate(
            supplier_count=Count('suppliers')
        )
        avg_suppliers_per_product = products_with_suppliers.aggregate(
            avg=Avg('supplier_count')
        )['avg'] or 0
        
        # Stok dağılımı
        stock_distribution = {
            '0-10': urunler.filter(miktar__gte=0, miktar__lt=10).count(),
            '10-50': urunler.filter(miktar__gte=10, miktar__lt=50).count(),
            '50-100': urunler.filter(miktar__gte=50, miktar__lt=100).count(),
            '100+': urunler.filter(miktar__gte=100).count(),
        }
        
        return Response({
            'success': True,
            'message': 'Stok analizi başarıyla oluşturuldu',
            'data': {
                'en_yuksek_stoklu_urunler': top_stock_products,
                'en_degerli_urunler': top_value_products,
                'dusuk_stok_urunler': low_stock_list,
                'ortalama_tedarikci_sayisi': round(float(avg_suppliers_per_product), 2),
                'stok_dagilimi': stock_distribution,
                'analiz_tarihi': timezone.now().isoformat(),
            }
        }, status=status.HTTP_200_OK)


class SupplierAnalysisView(generics.GenericAPIView):
    """
    Tedarikçi Analizi endpoint'i
    GET: Tedarikçiler hakkında detaylı analiz getirir
    """
    
    def get(self, request, *args, **kwargs):
        """Tedarikçi analizini oluşturur"""
        suppliers = Supplier.objects.all()
        
        # En fazla stok sağlayan tedarikçiler
        top_suppliers_by_stock = suppliers.order_by('-miktar')[:5]
        top_stock_suppliers = [{
            'id': supplier.id,
            'name': supplier.name,
            'miktar': supplier.miktar,
            'quality': supplier.quality,
            'lead_time': supplier.lead_time,
            'cost': float(supplier.cost),
            'urun_adi': supplier.urun.ad,
        } for supplier in top_suppliers_by_stock]
        
        # En hızlı teslimat yapan tedarikçiler
        fastest_suppliers = suppliers.order_by('lead_time')[:5]
        fastest_list = [{
            'id': supplier.id,
            'name': supplier.name,
            'lead_time': supplier.lead_time,
            'quality': supplier.quality,
            'miktar': supplier.miktar,
            'urun_adi': supplier.urun.ad,
        } for supplier in fastest_suppliers]
        
        # En uygun maliyetli tedarikçiler
        cheapest_suppliers = suppliers.order_by('cost')[:5]
        cheapest_list = [{
            'id': supplier.id,
            'name': supplier.name,
            'cost': float(supplier.cost),
            'quality': supplier.quality,
            'miktar': supplier.miktar,
            'urun_adi': supplier.urun.ad,
        } for supplier in cheapest_suppliers]
        
        # Kalite bazında analiz
        quality_analysis = suppliers.values('quality').annotate(
            count=Count('id'),
            avg_lead_time=Avg('lead_time'),
            avg_cost=Avg('cost'),
            total_stock=Sum('miktar')
        ).order_by('quality')
        
        # Teslimat süresi dağılımı
        lead_time_distribution = {
            '0-3 gün': suppliers.filter(lead_time__gte=0, lead_time__lt=3).count(),
            '3-7 gün': suppliers.filter(lead_time__gte=3, lead_time__lt=7).count(),
            '7-14 gün': suppliers.filter(lead_time__gte=7, lead_time__lt=14).count(),
            '14+ gün': suppliers.filter(lead_time__gte=14).count(),
        }
        
        return Response({
            'success': True,
            'message': 'Tedarikçi analizi başarıyla oluşturuldu',
            'data': {
                'en_fazla_stok_saglayan': top_stock_suppliers,
                'en_hizli_teslimat': fastest_list,
                'en_uygun_maliyetli': cheapest_list,
                'kalite_bazinda_analiz': list(quality_analysis),
                'teslimat_suresi_dagilimi': lead_time_distribution,
                'analiz_tarihi': timezone.now().isoformat(),
            }
        }, status=status.HTTP_200_OK)


# ==================== GRAFİKLER ====================

class StockChartView(generics.GenericAPIView):
    """
    Stok Grafik Verileri endpoint'i
    GET: Grafik oluşturmak için stok verilerini getirir
    """
    
    def get(self, request, *args, **kwargs):
        """Stok grafik verilerini oluşturur"""
        urunler = Urun.objects.all()
        
        # Ürün adları ve miktarları (Bar Chart için)
        bar_chart_data = {
            'labels': [urun.ad for urun in urunler],
            'datasets': [{
                'label': 'Stok Miktarı',
                'data': [urun.miktar for urun in urunler],
                'backgroundColor': 'rgba(54, 162, 235, 0.6)',
                'borderColor': 'rgba(54, 162, 235, 1)',
                'borderWidth': 1
            }]
        }
        
        # Stok değerleri (Pie Chart için)
        pie_chart_data = {
            'labels': [urun.ad for urun in urunler],
            'datasets': [{
                'label': 'Stok Değeri (TL)',
                'data': [float(urun.miktar * urun.fiyat) for urun in urunler],
                'backgroundColor': [
                    'rgba(255, 99, 132, 0.6)',
                    'rgba(54, 162, 235, 0.6)',
                    'rgba(255, 206, 86, 0.6)',
                    'rgba(75, 192, 192, 0.6)',
                    'rgba(153, 102, 255, 0.6)',
                    'rgba(255, 159, 64, 0.6)',
                ] * (len(urunler) // 6 + 1)
            }]
        }
        
        # Stok seviyeleri dağılımı (Doughnut Chart için)
        stock_levels = {
            'Düşük (0-10)': urunler.filter(miktar__gte=0, miktar__lt=10).count(),
            'Orta (10-50)': urunler.filter(miktar__gte=10, miktar__lt=50).count(),
            'Yüksek (50-100)': urunler.filter(miktar__gte=50, miktar__lt=100).count(),
            'Çok Yüksek (100+)': urunler.filter(miktar__gte=100).count(),
        }
        
        doughnut_chart_data = {
            'labels': list(stock_levels.keys()),
            'datasets': [{
                'label': 'Stok Seviyesi Dağılımı',
                'data': list(stock_levels.values()),
                'backgroundColor': [
                    'rgba(255, 99, 132, 0.6)',
                    'rgba(255, 206, 86, 0.6)',
                    'rgba(54, 162, 235, 0.6)',
                    'rgba(75, 192, 192, 0.6)',
                ]
            }]
        }
        
        return Response({
            'success': True,
            'message': 'Stok grafik verileri başarıyla oluşturuldu',
            'data': {
                'bar_chart': bar_chart_data,
                'pie_chart': pie_chart_data,
                'doughnut_chart': doughnut_chart_data,
                'olusturma_tarihi': timezone.now().isoformat(),
            }
        }, status=status.HTTP_200_OK)


class SupplierChartView(generics.GenericAPIView):
    """
    Tedarikçi Grafik Verileri endpoint'i
    GET: Grafik oluşturmak için tedarikçi verilerini getirir
    """
    
    def get(self, request, *args, **kwargs):
        """Tedarikçi grafik verilerini oluşturur"""
        suppliers = Supplier.objects.all()
        
        # Kalite bazında dağılım (Bar Chart için)
        quality_data = suppliers.values('quality').annotate(
            count=Count('id')
        ).order_by('quality')
        
        quality_bar_chart = {
            'labels': [item['quality'] for item in quality_data],
            'datasets': [{
                'label': 'Tedarikçi Sayısı',
                'data': [item['count'] for item in quality_data],
                'backgroundColor': 'rgba(75, 192, 192, 0.6)',
                'borderColor': 'rgba(75, 192, 192, 1)',
                'borderWidth': 1
            }]
        }
        
        # Teslimat süresi dağılımı (Line Chart için)
        lead_time_data = suppliers.values('lead_time').annotate(
            count=Count('id')
        ).order_by('lead_time')
        
        line_chart_data = {
            'labels': [f"{item['lead_time']} gün" for item in lead_time_data],
            'datasets': [{
                'label': 'Tedarikçi Sayısı',
                'data': [item['count'] for item in lead_time_data],
                'borderColor': 'rgba(153, 102, 255, 1)',
                'backgroundColor': 'rgba(153, 102, 255, 0.2)',
                'tension': 0.4,
                'fill': True
            }]
        }
        
        # Tedarikçi stok dağılımı (Pie Chart için)
        top_suppliers = suppliers.order_by('-miktar')[:10]
        supplier_pie_chart = {
            'labels': [supplier.name for supplier in top_suppliers],
            'datasets': [{
                'label': 'Mevcut Stok',
                'data': [supplier.miktar for supplier in top_suppliers],
                'backgroundColor': [
                    'rgba(255, 99, 132, 0.6)',
                    'rgba(54, 162, 235, 0.6)',
                    'rgba(255, 206, 86, 0.6)',
                    'rgba(75, 192, 192, 0.6)',
                    'rgba(153, 102, 255, 0.6)',
                    'rgba(255, 159, 64, 0.6)',
                ] * (len(top_suppliers) // 6 + 1)
            }]
        }
        
        # Ürün başına tedarikçi sayısı (Bar Chart için)
        urunler = Urun.objects.annotate(
            supplier_count=Count('suppliers')
        ).order_by('-supplier_count')[:10]
        
        product_supplier_chart = {
            'labels': [urun.ad for urun in urunler],
            'datasets': [{
                'label': 'Tedarikçi Sayısı',
                'data': [urun.supplier_count for urun in urunler],
                'backgroundColor': 'rgba(255, 159, 64, 0.6)',
                'borderColor': 'rgba(255, 159, 64, 1)',
                'borderWidth': 1
            }]
        }
        
        return Response({
            'success': True,
            'message': 'Tedarikçi grafik verileri başarıyla oluşturuldu',
            'data': {
                'quality_bar_chart': quality_bar_chart,
                'lead_time_line_chart': line_chart_data,
                'supplier_stock_pie_chart': supplier_pie_chart,
                'product_supplier_chart': product_supplier_chart,
                'olusturma_tarihi': timezone.now().isoformat(),
            }
        }, status=status.HTTP_200_OK)
