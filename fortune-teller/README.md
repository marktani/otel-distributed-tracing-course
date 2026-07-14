# fortune-teller

A fortune-telling service in TypeScript.

## API

## Development

1. The Project Setup
Create a new directory for the service and install the necessary OTel packages.

```sh
mkdir fortune-teller && cd fortune-teller
npm init -y
npm install typescript ts-node express @types/express @types/node
npm install @opentelemetry/api @opentelemetry/sdk-node @opentelemetry/auto-instrumentations-node @opentelemetry/exporter-trace-otlp-grpc
```