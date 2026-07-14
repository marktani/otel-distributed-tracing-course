import logging
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource

logger = logging.getLogger(__name__)

def setup_otel():
    resource = Resource.create({"service.name": "oracle"})
    provider = TracerProvider(resource=resource)
    
    # reads endpoint from OTEL_EXPORTER_OTLP_ENDPOINT
    exporter = OTLPSpanExporter(insecure=True)
    
    provider.add_span_processor(SimpleSpanProcessor(exporter))
    trace.set_tracer_provider(provider)
    logger.info("OpenTelemetry initialized")