# Flask Learning Journey - Library Notes

## Core Libraries

### Flask
- Main framework for web applications
- Handles routing, requests, and responses
- Basic usage: `from flask import Flask`

### Templating
- `render_template`: Renders HTML templates
    - Example: `render_template('index.html', data=data)`
- Supports Jinja2 templating engine

### Request Handling
- `request`: Handles HTTP requests
    - Access form data: `request.form`
    - Access query parameters: `request.args`
    - Get request method: `request.method`

### Response Management
- `make_response`: Creates custom responses
    - Set cookies, headers, and status codes
    - Example: `make_response(render_template('index.html'), 200)`

### URL Management
- `url_for`: Generates URLs for routes
    - Example: `url_for('home')`
    - Handles dynamic URLs with parameters

### Navigation
- `redirect`: Redirects to different routes
    - Example: `redirect(url_for('login'))`
    - Can specify status codes

## Installation
```bash
pip install flask
```

## Basic Setup
```python
from flask import Flask, render_template, request, make_response, url_for, redirect

app = Flask(__name__)
```

