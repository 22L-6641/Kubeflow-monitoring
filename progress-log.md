# Progress Log

- 2026-12-06: Inspected Windows 11, 8 logical CPUs, 15.78 GB RAM, Docker, kubectl, Python.
- 2026-12-06: Installed kind 0.33.0 and Helm 4.3.2; repaired Docker Desktop 4.101.0.
- 2026-12-06: Moved Docker WSL storage to D: and corrected disk pressure on C:.
- 2026-12-06: Created Kind cluster mlops-lab with Kubernetes v1.37.0; node and kube-system pods Ready.
- 2026-12-06: Installed Kubeflow Pipelines 2.18.1 standalone.
- 2026-12-06: Fixed Kind local-path provisioner exec-format issue with rancher/local-path-provisioner:v0.0.32.
- 2026-12-06: Fixed CoreDNS exec-format issue with coredns/coredns:1.12.1 and verified in-cluster DNS.
- 2026-12-06: Kubeflow Pods are Running/Ready; monitoring phase in progress.
- 2026-12-06: kube-prometheus-stack installed in monitoring namespace; all monitoring pods Running.
- 2026-12-06: Verified KFP /metrics endpoint; applied and verified KFP ServiceMonitor, with up{namespace="kubeflow"}=1.
- 2026-12-06: Uploaded load-and-fail through the KFP UI and verified the pipeline graph.
- 2026-12-06: Started healthy-load-180s-ui through the UI; burn_seconds=180, should_fail=false; final KFP status Succeeded.
- 2026-12-06: Created Grafana dashboard UID kubeflow-pipelines-health with all four requested panels.
- 2026-12-06: Started failing-load-30s-ui through the UI; burn_seconds=30, should_fail=true; final KFP status Failed and pod status Error/Failed.
- 2026-12-06: Prometheus alert KubeflowPipelineStepFailed reached firing state after for=1m; Alertmanager contains the alert.
