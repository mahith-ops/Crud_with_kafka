# Startup/Shutdown Integration Documentation

## Overview

This document describes the startup and shutdown event handlers that have been integrated into the Kafka CRUD application, following the pattern from your reference code.

## Changes Made

### 1. New Files Created

#### `core/events.py`

- **Purpose**: Handles application startup and shutdown events
- **Key Features**:
  - `create_start_app_handler()`: Creates startup event handler
  - `create_stop_app_handler()`: Creates shutdown event handler
  - `run_consumer_async()`: Runs Kafka consumer in async context
  - Automatic consumer task management

#### `core/logging.py`

- **Purpose**: Centralized logging configuration
- **Key Features**:
  - `ColoredFormatter`: Color-coded console output
  - `JSONFormatter`: Structured JSON logging
  - `setup_logging()`: Configurable logging setup
  - Environment-based log level configuration

### 2. Modified Files

#### `main.py`

- **Added**:
  - CORS middleware configuration
  - Startup/shutdown event handlers
  - Enhanced health check endpoints
  - Structured logging setup
  - Environment-based configuration

#### `core/config.py`

- **Added**:
  - Project metadata (name, version, description)
  - Environment detection
  - API configuration
  - Logging settings
  - CORS configuration

#### `consumer.py`

- **Enhanced**:
  - Structured logging with emojis
  - Better error handling
  - Graceful shutdown support
  - Async compatibility

## Key Features

### 1. Automatic Consumer Startup

- Kafka consumer starts automatically when the FastAPI app starts
- Consumer runs in a background task to avoid blocking the API
- Proper task cancellation on app shutdown

### 2. Enhanced Logging

- Color-coded console output for development
- JSON structured logging for production
- Configurable log levels via environment variables
- Emoji-enhanced log messages for better readability

### 3. Health Monitoring

- Multiple health check endpoints:
  - `/` - Root endpoint with app info
  - `/health` - Basic health check
  - `/api-status` - Detailed API status with available endpoints

### 4. Environment Configuration

- Development vs Production mode detection
- Configurable via environment variables
- Sensible defaults for all settings

## Usage

### Starting the Application

```bash
# Using uvicorn directly
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

# Using the test script
python test_startup.py
```

### Environment Variables

Create a `.env` file with:

```env
# Project settings
PROJECT_NAME="Kafka CRUD API"
VERSION="1.0.0"
ENVIRONMENT="development"
DEBUG=true

# Logging
LOG_LEVEL="INFO"
LOG_FORMAT="colored"  # or "json"

# CORS
ALLOWED_HOSTS="localhost,127.0.0.1"

# Kafka (existing)
KAFKA_BOOTSTRAP="localhost:9092"
KAFKA_TOPIC="items.commands"
KAFKA_GROUP="item-workers"

# MongoDB (existing)
MONGO_URI="mongodb://localhost:27017"
MONGO_DB="kcrud_db"
MONGO_COLL="items"
```

## Architecture Flow

```
Application Startup
├── Setup Logging
├── Initialize FastAPI App
├── Configure CORS
├── Register Event Handlers
│   ├── Startup Handler
│   │   └── Start Kafka Consumer (Background Task)
│   └── Shutdown Handler
│       └── Cancel Consumer Task
└── Start API Server

Application Shutdown
├── Receive Shutdown Signal
├── Execute Shutdown Handler
│   ├── Cancel Consumer Task
│   └── Wait for Cleanup
└── Stop API Server
```

## Benefits

1. **Automatic Consumer Management**: No need to run consumer separately
2. **Graceful Shutdown**: Proper cleanup of resources
3. **Enhanced Monitoring**: Better health checks and logging
4. **Production Ready**: Environment-based configuration
5. **Developer Friendly**: Color-coded logs and clear error messages

## Testing

Run the test script to verify everything works:

```bash
python test_startup.py
```

This will test:

- Application startup
- All health check endpoints
- Basic functionality
- Proper response formats

## Next Steps

1. **Add Authentication**: Implement JWT or OAuth2
2. **Add Metrics**: Prometheus metrics collection
3. **Add Tracing**: Distributed tracing with OpenTelemetry
4. **Add Tests**: Comprehensive unit and integration tests
5. **Add Monitoring**: Health checks for Kafka and MongoDB connectivity
