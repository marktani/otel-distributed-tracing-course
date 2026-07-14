GOLANGCI_LINT_VERSION ?= v2.8.0

.PHONY: fmt vet lint test ci install-tools

fmt:
	gofmt -s -w .

vet:
	go vet ./...

lint:
	golangci-lint run ./...

test:
	go test ./...

ci: fmt vet lint test