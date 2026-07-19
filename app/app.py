from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>CloudOps Platform Dashboard</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background-color: #f4f7fb;
                margin: 0;
                padding: 0;
            }
            header {
                background-color: #1f2937;
                color: white;
                padding: 30px;
                text-align: center;
            }
            .container {
                padding: 30px;
            }
            .card {
                background: white;
                padding: 20px;
                margin-bottom: 20px;
                border-radius: 10px;
                box-shadow: 0px 2px 8px rgba(0,0,0,0.1);
            }
            .status {
                color: green;
                font-weight: bold;
            }
            ul {
                line-height: 1.8;
            }
        </style>
    </head>
    <body>
        <header>
            <h1>CloudOps Platform Dashboard</h1>
            <p>Production-grade Kubernetes platform demo using Helm, ArgoCD, GitOps, and Observability</p>
        </header>

        <div class="container">
            <div class="card">
                <h2>Application Status</h2>
                <p class="status">Running Successfully</p>
            </div>

            <div class="card">
                <h2>Kubernetes Platform Features</h2>
                <ul>
                    <li>Kubernetes networking using Services and Ingress</li>
                    <li>Helm-based reusable deployments</li>
                    <li>GitOps workflow using GitHub and ArgoCD</li>
                    <li>Cluster observability using Prometheus and Grafana</li>
                    <li>Horizontal Pod Autoscaling</li>
                    <li>Node failure simulation and workload recovery</li>
                    <li>Platform engineering using reusable deployment standards</li>
                </ul>
            </div>

            <div class="card">
                <h2>GitOps Workflow</h2>
                <p>Application configuration is stored in GitHub. ArgoCD continuously monitors the Git repository and syncs the latest changes to Kubernetes.</p>
            </div>

            <div class="card">
                <h2>Observability</h2>
                <p>Prometheus and Grafana are used to monitor pod health, node resource usage, scaling behavior, and application availability.</p>
            </div>
        </div>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "UP",
        "message": "CloudOps Platform Dashboard is healthy"
    })

@app.route("/version")
def version():
    return jsonify({
        "version": "1.0.0",
        "environment": "production-demo"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)