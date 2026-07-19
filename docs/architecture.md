\# Production-Grade Kubernetes Platform Architecture



This project demonstrates a production-grade Kubernetes platform architecture using a custom Flask web application, Docker, Kubernetes, Helm, ArgoCD, GitOps, Prometheus, and Grafana.



The application was created from scratch as a CloudOps Platform Dashboard. It exposes a home page, health endpoint, and version endpoint. The application was containerized using Docker and pushed to Docker Hub. Kubernetes was used to deploy the application using Deployments, Services, health probes, resource limits, and Horizontal Pod Autoscaling.



Helm was used to convert Kubernetes YAML files into reusable deployment templates. ArgoCD was configured to implement GitOps, where GitHub acts as the source of truth and ArgoCD continuously syncs the desired state into the Kubernetes cluster.



The platform includes observability using Prometheus and Grafana. Metrics such as pod CPU, pod memory, node CPU, node memory, pod restarts, deployment status, and HPA behavior were monitored.



Node failure simulation was performed using cordon and drain commands. Since Minikube is a single-node cluster, full rescheduling to another node was limited, but the process demonstrated how Kubernetes handles node scheduling and recovery in a production environment.

