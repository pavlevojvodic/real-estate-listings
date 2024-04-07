"""
Real estate listings API with multi-language support, reservations, and customer messaging.
"""
from django.http import JsonResponse
from django.core.mail import send_mail
from django.conf import settings
from rest_framework.decorators import api_view
from rest_framework.generics import ListAPIView
from rest_framework import serializers
from .models import PropertyType, Location, Property, Reservation, Newsletter, CustomerMessage, Translation


class PropertyTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyType
        fields = "__all__"
        depth = 2


class PropertySerializer(serializers.ModelSerializer):
    class Meta:
        model = Property
        fields = "__all__"
        depth = 2


class PropertyTypeListView(ListAPIView):
    serializer_class = PropertyTypeSerializer
    queryset = PropertyType.objects.all()


class PropertyListView(ListAPIView):
    serializer_class = PropertySerializer
    queryset = Property.objects.all()


@api_view(['GET'])
def load_all_data(request):
    """Load all properties with types and locations for the homepage."""
    properties = Property.objects.select_related('type', 'location').all()
    data = [{
        "id": p.id, "title": p.title, "subtitle": p.subtitle,
        "images": p.images, "lowest_price": str(p.lowest_price) if p.lowest_price else None,
        "lat": str(p.lat), "long": str(p.long), "currency": p.currency,
        "rooms": p.rooms_number, "features_eng": p.features_eng,
        "type": p.type.name if p.type else None,
        "location": p.location.name if p.location else None,
    } for p in properties]
    return JsonResponse({"properties": data})


@api_view(['GET'])
def property_detail(request, property_id):
    """Get a single property by ID."""
    try:
        p = Property.objects.select_related('type', 'location').get(id=property_id)
        return JsonResponse({
            "id": p.id, "title": p.title, "subtitle": p.subtitle,
            "images": p.images, "description_eng": p.description_eng,
            "description_ger": p.description_ger, "rooms": p.rooms_number,
            "lowest_price": str(p.lowest_price) if p.lowest_price else None,
            "lat": str(p.lat), "long": str(p.long),
        })
    except Property.DoesNotExist:
        return JsonResponse({"error": "Property not found"}, status=404)


@api_view(['POST'])
def create_reservation(request):
    """Create a property reservation."""
    data = request.data
    try:
        reservation = Reservation.objects.create(
            apartment_id=data["property_id"],
            user_name=data["user_name"],
            user_email=data["user_email"],
            user_phone=data.get("user_phone", ""),
            reservation_date_start=data["date_start"],
            reservation_date_end=data["date_end"],
        )
        return JsonResponse({"success": True, "reservation_id": reservation.id}, status=201)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@api_view(['POST'])
def newsletter(request):
    """Subscribe to the newsletter."""
    email = request.data.get("email")
    if email:
        Newsletter.objects.create(email=email)
        return JsonResponse({"success": True})
    return JsonResponse({"error": "Email required"}, status=400)


@api_view(['POST'])
def customer_message(request):
    """Submit a customer inquiry."""
    data = request.data
    msg = CustomerMessage.objects.create(
        customer_name=data.get("name", ""),
        email=data.get("email", ""),
        subject=data.get("subject", ""),
        message=data.get("message", ""),
    )
    return JsonResponse({"success": True, "message_id": msg.id})


@api_view(['GET'])
def translations(request):
    """Return translations grouped by language."""
    keywords = list(Translation.objects.values_list('keyword', flat=True))
    eng = list(Translation.objects.values_list('english', flat=True))
    ger = list(Translation.objects.values_list('german', flat=True))
    sr = list(Translation.objects.values_list('serbian', flat=True))
    return JsonResponse({"eng": dict(zip(keywords, eng)), "ger": dict(zip(keywords, ger)), "sr": dict(zip(keywords, sr))})
