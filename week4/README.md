# Digisol Week 4 - Nginx Load Balancing and Hardening

## Project overview
This project implements an Nginx gateway distributing HTTPS requests
across three Flask backend services on one Ubuntu EC2 instance.

## Backend services
- Backend-1: 127.0.0.1:5001
- Backend-2: 127.0.0.1:5002
- Backend-3: 127.0.0.1:5003

## Load balancing methods
- Round robin
- Weighted load balancing
- Least connections
- IP hash (sticky sessions)

## Health checks and failover
The upstream configuration uses max_fails=2 and fail_timeout=10s.
Nginx Open Source uses passive health checks. Backend failure was
tested by stopping one service and checking that traffic continued
through the remaining services.

## Security
- TLS 1.2 and TLS 1.3
- Nginx version hiding
- X-Content-Type-Options
- X-Frame-Options
- Referrer-Policy
- Strict-Transport-Security
- Request rate limiting using limit_req
- HTTP 429 rate-limit rejection

## TLS test results
TLS 1.2 negotiated using ECDHE-RSA-AES256-GCM-SHA384.
TLS 1.3 negotiated using TLS_AES_256_GCM_SHA384.
The certificate is self-signed, so verification code 18 is expected.
SSL Labs public testing was not performed because digisol.test is
a local hostname rather than a public domain.

## Architecture
The client connects to Nginx over HTTPS on port 443. Nginx distributes
requests to three Flask backends on ports 5001, 5002 and 5003.

See docs/architecture.md for the diagram.

## Configuration
- configs/load-balancer.conf
- configs/app.py
- tests/ (test evidence)

## Validation
Run sudo nginx -t to validate the configuration.
Run sudo systemctl reload nginx to reload Nginx.
