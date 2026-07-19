\# Cluster Scaling Analysis



Horizontal Pod Autoscaling was configured for the CloudOps Platform Dashboard application. The HPA was configured with a minimum of 2 replicas and a maximum of 5 replicas. CPU utilization was used as the scaling metric.



During the scaling test, a load generator pod was created using BusyBox. The load generator continuously sent requests to the Kubernetes service. As CPU usage increased, the HPA monitored the deployment and increased the number of pod replicas.



This demonstrated how Kubernetes can automatically scale application workloads based on resource utilization. In production environments, this helps maintain application availability and performance during traffic spikes.

