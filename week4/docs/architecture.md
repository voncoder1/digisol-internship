# Week 4 Architecture

```mermaid
flowchart TD
    A[Client Browser] -->|HTTPS 443| B[Nginx Gateway]
    B --> C[Load Balancer]
    C --> D[Backend 1 :5001]
    C --> E[Backend 2 :5002]
    C --> F[Backend 3 :5003]

eof
