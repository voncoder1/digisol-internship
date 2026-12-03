# Week 4 Architecture: Nginx Load Balancer

```mermaid
flowchart TD
    A[Client Browser] --> B[HTTPS Nginx Load Balancer]
    B --> C[Backend 1 - Port 5001]
    B --> D[Backend 2 - Port 5002]
    B --> E[Backend 3 - Port 5003]
