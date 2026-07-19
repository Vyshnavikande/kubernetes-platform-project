\# Learning Summary



In this project, I designed and implemented a Kubernetes platform from scratch. I started by creating a Flask-based CloudOps Platform Dashboard website. I then containerized the application using Docker and pushed the image to Docker Hub.



After that, I deployed the application to Kubernetes using Deployments and Services. I added readiness and liveness probes to monitor application health. I also configured resource requests and limits to support better workload management.



Next, I converted the Kubernetes manifests into a reusable Helm chart. This made the deployment more flexible and easier to manage across environments. I then implemented GitOps using GitHub and ArgoCD. ArgoCD continuously monitored the GitHub repository and synchronized changes into the Kubernetes cluster.



I also configured Horizontal Pod Autoscaling to analyze cluster scaling behavior. A load generator was used to create traffic and observe pod scaling. Finally, I installed Prometheus and Grafana to monitor cluster health, pod metrics, and node resource usage.



The main problems faced during the project were Docker image tagging, waiting for metrics-server to show CPU metrics, and understanding node failure simulation limitations in a single-node Minikube cluster. These issues were resolved by verifying Docker Hub image names, waiting for metrics collection, and documenting the limitation of local Minikube compared to a production multi-node cluster.

