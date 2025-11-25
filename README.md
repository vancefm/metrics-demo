# Prometheus and Grafana Demo Project

This project demonstrates how to integrate Prometheus and Grafana for monitoring and visualization of metrics. It includes configuration files for both tools and a Docker setup to run them together.

## Project Structure

```
metrics-demo
├── prometheus
│   ├── prometheus.yml
│   └── alerts.yml
├── grafana
│   ├── provisioning
│   │   ├── dashboards
│   │   │   └── dashboard.json
│   │   └── datasources
│   │       └── prometheus.yml
│   └── Dockerfile
├── docker-compose.yml
├── .gitignore
└── README.md
```

## Setup Instructions

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd metrics-demo
   ```

2. **Build and Run with Docker Compose**
   Ensure you have Docker and Docker Compose installed. Then run:
   ```bash
   docker-compose up -d
   ```

3. **Access Grafana**
   Open your browser and go to `http://localhost:3000`. The default login is:
   - Username: `admin`
   - Password: `admin`

4. **Access Prometheus**
   Open your browser and go to `http://localhost:9090` to access the Prometheus UI.

## Configuration Files

- **Prometheus Configuration (`prometheus/prometheus.yml`)**: This file contains the main configuration for Prometheus, including scrape configurations and alerting rules.

- **Alerting Rules (`prometheus/alerts.yml`)**: This file defines the alerting rules for Prometheus.

- **Grafana Dashboard (`grafana/provisioning/dashboards/dashboard.json`)**: This JSON file defines the layout and panels for the Grafana dashboard.

- **Prometheus Data Source for Grafana (`grafana/provisioning/datasources/prometheus.yml`)**: This file configures Grafana to connect to the Prometheus server.

- **Grafana Dockerfile (`grafana/Dockerfile`)**: This file contains the instructions to build the Grafana Docker image.

- **Docker Compose File (`docker-compose.yml`)**: This file defines the services for running Prometheus and Grafana together.

## .gitignore

This file specifies files and directories that should be ignored by Git, such as build artifacts and logs.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.