# BMI Calculator

## Overview

A simple multi-step Body Mass Index (BMI) calculator web application built with Flask. Users enter their name, weight, and height across three steps, and the application calculates their BMI and displays their health category (Underweight, Normal, Overweight, or Obese).

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Template Engine**: Jinja2 templates served by Flask
- **Styling**: Static CSS files in `/static/css/`
- **Structure**: Multi-step form wizard pattern with 3 sequential pages (step1.html, step2.html, step3.html)
- **Design Pattern**: Each step is a separate HTML template with shared styling and consistent header/footer layout

### Backend Architecture
- **Framework**: Flask (Python web framework)
- **Routing**: Simple route-based navigation with POST form submissions
- **Session Management**: Flask sessions used to persist user data (name, weight, height) across steps
- **Validation**: Server-side validation with redirects to enforce step completion order
- **Caching**: Disabled via response headers to ensure fresh content on each request

### Application Flow
1. Step 1: Collect user's name
2. Step 2: Collect weight (kg) and height (m)
3. Step 3: Calculate BMI and display category result

### Security
- Secret key for session management loaded from environment variable (`FLASK_SECRET_KEY`) with fallback to randomly generated token
- Input validation for numeric values in step 2

## External Dependencies

### Python Packages
- **Flask**: Web framework for routing, templating, and session management

### Environment Variables
- `FLASK_SECRET_KEY`: Optional secret key for Flask sessions (auto-generated if not provided)

### Static Assets
- CSS stylesheet at `/static/css/style.css` for application styling