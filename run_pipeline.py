from kfp import Client

client = Client(host="http://host.docker.internal:8888")
healthy = client.create_run_from_pipeline_package(
    "load_pipeline.yaml",
    arguments={"burn_seconds": 180, "should_fail": False},
    run_name="healthy-load-180s",
)
print(healthy.run_id)
