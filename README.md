# Real Estate Listings API

A Django REST API for a **multilingual real estate platform** (English, German, Serbian) with property listings, reservations, and customer inquiries.

## Features

- **Property Listings** - Search by type, location, price range
- **Reservations** - Date-range booking system
- **Multi-language** - EN/DE/SR translations
- **Newsletter** - Email subscription
- **Customer Messaging** - Inquiry form with email notification
- **GPS Coordinates** - Map integration support

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/properties` | List all properties |
| GET | `/api/load_all_data` | Homepage data |
| GET | `/api/property/<id>/` | Property details |
| POST | `/api/reservation` | Create booking |
| POST | `/api/newsletter` | Subscribe |
| POST | `/api/customer_message` | Send inquiry |
| GET | `/api/translations` | i18n strings |
