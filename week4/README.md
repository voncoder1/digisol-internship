# Week 4: Nginx Load Balancing and Hardening

## Project overview

This project implements an Nginx reverse proxy and load balancer distributing incoming HTTPS requests across three Flask backend applications.

## Architecture

The Nginx gateway receives client requests and forwards them to three backend services running locally on ports 5001, 5002 and 5003.

See [architecture.md](architecture.md).

## Backend services

- Backend-1: 127.0.0.1:5001
- Backend-2: 127.0.0.1:5002
- Backend-3: 127.0.0.1:5003

Each backend returns its own name so that load distribution can be verified.

## Load balancing algorithms tested

1. Round robin: distributes requests sequentially across available backends.
2. Weighted: assigns different traffic proportions according to configured weights.
3. Least connections: selects the backend with the fewest active connections.
4. IP hash: uses the client's IP address to maintain session consistency.

Individual configurations are in `configs/algorithms/`.
Test outputs are in `tests/algorithms/`.

## Failover

Passive health checks use `max_fails=2` and `fail_timeout=10s`.

During testing, Backend-2 was stopped. Nginx continued serving requests through Backend-1 and Backend-3.

See `tests/failover-results.txt`.

## Security hardening

- TLS 1.2 and TLS 1.3 enabled.
- Nginx version information hidden with `server_tokens off`.
- Security headers configured.
- Request rate limiting configured with `limit_req`.
- Excess requests return HTTP 429.

The final Nginx configuration is in `configs/nginx-load-balancer.conf`.

## TLS testing

TLS 1.2 and TLS 1.3 were tested using OpenSSL. The certificate is self-signed and is intended for this lab environment. The certificate verification warning is expected.

The local test domain `digisol.test` is not publicly registered, so a public SSL Labs assessment was not performed.

See `tests/tls12-test.txt` and `tests/tls13-test.txt`.

## Important technical note

The health checks in this project are passive. Open-source Nginx marks an upstream server unavailable after the configured failures; it does not perform active health checks by default.

## Project files

- `configs/`: final Nginx configuration and algorithm configurations.
- `tests/`: algorithm, failover, TLS and security test evidence.
- `architecture.md`: architecture diagram.
