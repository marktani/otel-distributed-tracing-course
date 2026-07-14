# dice-roller

## Run an OTLP backend

Run `docker-compose up -d` to start Jaeger and Prometheus.

## Run the web server

```sh
go run .
```

## Roll some dice

```sh
curl --location localhost:8080/rolldice/alice; echo
curl --location localhost:8080/rolldice/alice; echo
curl --location localhost:8080/rolldice/bob; echo
```

## Explore traces in Jaeger

Open the Jaeger UI (usually at `http://localhost:16686`) and search for service `dice-roller`.

## Explore metrics in Prometheus

A couple example queries to explore:
- Current total: `dice_rolls_total`
- Rate per second: `rate(dice_rolls_total[1m])`
- Increase over 5m: `increase(dice_rolls_total[5m])`
- Filter by value: `dice_rolls_total{roll_value="6"}`

## Architecture

Explore the architecture with C4:

```sh
docker run -it --rm -p 8089:8080 \
  -v "$(pwd):/usr/local/structurizr" \
  -e STRUCTURIZR_WORKSPACE_FILENAME=workspace \
  structurizr/lite
```

Then navigate to [http://localhost:8089/](http://localhost:8089/).

## Development

Developer tasks and conventions:

- Format code:

```sh
make fmt
```

- Install linting tools:

```sh
make install-tools
```

- Run linters and tests:

```sh
make lint
make test
```