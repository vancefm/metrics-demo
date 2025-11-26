FROM grafana/grafana:latest

COPY provisioning/datasources/prometheus.yml /etc/grafana/provisioning/datasources/prometheus.yml
COPY provisioning/dashboards/dashboards.yml /etc/grafana/provisioning/dashboards/dashboards.yml
COPY provisioning/dashboards/dashboard.json /etc/grafana/provisioning/dashboards/dashboard.json

USER grafana

EXPOSE 3000

CMD ["/run.sh"]