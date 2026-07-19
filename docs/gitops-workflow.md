\# GitOps Workflow



The GitOps workflow uses GitHub as the source of truth for Kubernetes and Helm configuration. ArgoCD continuously monitors the GitHub repository and compares the desired state in Git with the actual state in the Kubernetes cluster.



When a change is pushed to GitHub, such as a new Docker image version or Helm values update, ArgoCD detects the difference and synchronizes the change to the Kubernetes cluster. This reduces manual deployment work and improves consistency across environments.



Workflow:

1\. Developer updates application code.

2\. Docker image is built and pushed to Docker Hub.

3\. Helm values file is updated with the new image tag.

4\. Changes are committed and pushed to GitHub.

5\. ArgoCD detects the change.

6\. ArgoCD syncs the application to Kubernetes.

7\. Kubernetes performs rolling deployment.

8\. Application health is verified through pods, services, and health endpoints.

