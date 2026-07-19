\# Node Failure Simulation



Node failure simulation was performed using Kubernetes cordon and drain commands. The cordon command marked the node as unschedulable, which prevented new pods from being scheduled on that node. The drain command attempted to safely evict workloads from the node.



In this project, Minikube was used as a local single-node Kubernetes cluster. Because only one node was available, pods could not be fully rescheduled to another node. However, the test demonstrated the operational process used in production environments.



In a real multi-node Kubernetes cluster, after a node is drained, Kubernetes automatically recreates the affected pods on other available healthy nodes. This supports high availability and workload recovery.

