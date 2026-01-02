# Mock Product API

## Overview

This is a Flask-based mock API server designed to generate product data responses that simulate a Magento e-commerce staging environment. The API returns JSON product data structures matching the format used by Fahorro's Magento staging site, including cart buttons, pricing information, and product metadata.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Backend Framework
- **Technology**: Python Flask with Flask-CORS
- **Purpose**: Lightweight REST API server for generating mock product data
- **Design Pattern**: Single-file application with template-based response generation

### API Design
- **Response Format**: JSON matching Magento's product widget structure
- **Data Generation**: Uses a base template derived from real Magento API responses
- **CORS Support**: Enabled for cross-origin requests, allowing frontend testing from any domain

### Data Structure
The mock data follows Magento's product structure including:
- Add to cart button configuration with POST data and URLs
- Product comparison functionality
- Comprehensive pricing information (final, regular, special, MSRP)
- Formatted price HTML snippets
- Tax adjustment details

### Key Files
- `main.py`: Core Flask application containing the API endpoints and base product template
- `attached_assets/`: Reference data files showing the expected JSON structure format

## External Dependencies

### Python Packages
- **Flask**: Web framework for API endpoints
- **Flask-CORS**: Cross-origin resource sharing support for API access
- **json**: JSON serialization (standard library)
- **random**: Randomization utilities (standard library)

### External Services
- None - this is a self-contained mock server that simulates responses from `mcstaging.fahorro.com`

### Database
- None - all data is generated from in-memory templates