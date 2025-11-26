# Metrics Demo - Prometheus & Grafana Setup

A complete monitoring stack demonstration with a Python Flask application that generates Prometheus metrics, visualized through Grafana dashboards.

## Project Structure

```
metrics-demo
├── test-client
│   ├── client.py
│   ├── requirements.txt
│   └── Dockerfile
├── prometheus
│   ├── prometheus.yml
│   └── alerts.yml
├── grafana
│   ├── provisioning
│   │   ├── dashboards
│   │   │   ├── dashboard.json
│   │   │   └── dashboards.yml
│   │   └── datasources
│   │       └── prometheus.yml
│   └── Dockerfile
├── docker-compose.yml
├── .gitignore
└── README.md
```

## Overview

This project includes:

- **Test Client**: A Python Flask application that generates custom Prometheus metrics
- **Prometheus**: Time-series database for collecting and storing metrics
- **Grafana**: Visualization and dashboarding platform for monitoring
- **Docker Compose**: Orchestration to run all services together

## Quick Start

### Prerequisites

- Docker
- Docker Compose

### Setup & Run

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd metrics-demo
   ```

2. **Start the Stack**
   ```bash
   docker-compose up -d
   ```

3. **Verify Services**
   ```bash
   docker-compose ps
   ```

## Accessing the Services

### Grafana Dashboard
- **URL**: `http://localhost:3000`
- **Username**: `admin`
- **Password**: `admin`
- View pre-configured dashboards showing:
  - HTTP Request Rate (5m)
  - HTTP Request Duration (p95, p99 percentiles)
  - Event Processing Rate (5m)
  - Average Event Processing Duration

### Prometheus UI
- **URL**: `http://localhost:9090`
- Query metrics directly
- Check scrape targets under **Status > Targets**

### Test Client API
- **URL**: `http://localhost:8080`
- **Health Check**: `GET /health`
- **Metrics Endpoint**: `GET /metrics`
- **Trigger Event**: `POST /event?type=user_login`

## Component Details

### Test Client (`test-client/`)

A Flask application that generates Prometheus metrics:

- **HTTP Request Metrics**:
  - `http_requests_total`: Total HTTP requests by method, endpoint, and status code
  - `http_request_duration_seconds`: Request latency histogram

- **Event Metrics**:
  - `events_total`: Counter of processed events by type
  - `event_processing_duration_ms`: Gauge showing event processing time

The application automatically simulates events every 5 seconds with types: `user_login`, `user_logout`, `data_sync`, `error`.

**Files**:
- `client.py`: Main Flask application
- `requirements.txt`: Python dependencies (Flask, prometheus-client)
- `Dockerfile`: Container image definition

### Prometheus (`prometheus/`)

Time-series database configuration:

- **prometheus.yml**: Main configuration file
  - Scrapes metrics from test-client every 15 seconds
  - Loads alerting rules from `alerts.yml`
  
- **alerts.yml**: Alert rules
  - `HighCPUUsage`: Triggered when CPU > 80%
  - `HighMemoryUsage`: Triggered when memory > 80%
  - `DiskSpaceLow`: Triggered when disk space < 10%

### Grafana (`grafana/`)

Visualization and dashboarding:

- **provisioning/dashboards/dashboard.json**: Pre-built dashboard with 4 panels
- **provisioning/dashboards/dashboards.yml**: Dashboard provisioning configuration
- **provisioning/datasources/prometheus.yml**: Prometheus data source configuration
- **Dockerfile**: Grafana container setup

## Docker Networking

All services communicate via the `monitoring` network using service names as hostnames:
- `test-client:8080`
- `prometheus:9090`
- `grafana:3000`

## Useful Commands

### View Logs
```bash
docker-compose logs test-client
docker-compose logs prometheus
docker-compose logs grafana
```

### Stop Services
```bash
docker-compose down
```

### Rebuild Images
```bash
docker-compose build --no-cache
```

### Generate Test Metrics
```bash
# Health check
curl http://localhost:8080/health

# View raw metrics
curl http://localhost:8080/metrics

# Trigger an event
curl -X POST http://localhost:8080/event?type=user_login
```

## Prometheus Queries

### Common PromQL Queries

```promql
# Request rate over 5 minutes
rate(http_requests_total[5m])

# 95th percentile of request duration
histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[5m]))

# Event processing rate
rate(events_total[5m])

# Average event processing duration
avg(event_processing_duration_ms)

# Error rate by endpoint
rate(http_requests_total{status_code=~"5.."}[5m])
```

## Troubleshooting

### Prometheus shows "DOWN" for test-client

1. Verify test-client is running:
   ```bash
   docker-compose ps
   ```

2. Check test-client logs:
   ```bash
   docker-compose logs test-client
   ```

3. Rebuild test-client:
   ```bash
   docker-compose build --no-cache test-client
   docker-compose up -d
   ```

### No metrics in Grafana

1. Wait 15-30 seconds for Prometheus to scrape metrics
2. Check Prometheus UI: `http://localhost:9090/targets`
3. Verify test-client metrics endpoint:
   ```bash
   curl http://localhost:8080/metrics
   ```

### Dashboard not showing

1. Restart Grafana:
   ```bash
   docker-compose restart grafana
   ```

2. Refresh the browser page

## License

This project is licensed under the MIT License. See the LICENSE file for more details.