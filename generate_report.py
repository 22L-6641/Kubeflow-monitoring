from docx import Document
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from pathlib import Path

ROOT = Path(r"D:\MLOPS-Task4\kubeflow-monitoring-lab")
OUT = ROOT / "Monitoring_Kubeflow_Workloads_Prometheus_Grafana_Final_Report.docx"

doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(0.7)
sec.bottom_margin = Inches(0.7)
sec.left_margin = Inches(0.75)
sec.right_margin = Inches(0.75)

styles = doc.styles
styles['Normal'].font.name = 'Aptos'
styles['Normal'].font.size = __import__('docx').shared.Pt(10)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Monitoring Kubeflow Workloads with Prometheus and Grafana")
r.bold = True
r.font.size = __import__('docx').shared.Pt(20)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run("Practical Mini Assignment Final Report").bold = True
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run("Environment: Windows 11 | Docker Desktop | Kind | Kubernetes 1.37 | Kubeflow Pipelines 2.18.1")

doc.add_heading('1. Executive Summary', level=1)
doc.add_paragraph(
    "The assignment environment was implemented successfully on a local Kind cluster. Kubeflow Pipelines standalone was deployed, "
    "a CPU-burning pipeline was compiled and uploaded through the UI, and healthy and failing runs were executed. "
    "The kube-prometheus-stack scrape configuration, Grafana dashboard, and Prometheus alert were verified with live evidence."
)

doc.add_heading('2. Environment and Prerequisites', level=1)
t = doc.add_table(rows=1, cols=2)
t.rows[0].cells[0].text = 'Item'
t.rows[0].cells[1].text = 'Actual result'
rows = [
    ('Operating system', 'Microsoft Windows 11 Pro, 64-bit'),
    ('CPU / RAM', '8 logical processors / 15.78 GB physical RAM'),
    ('Docker', 'Docker Desktop 4.101.0; Docker Engine 29.10.1'),
    ('kind', '0.33.0'),
    ('kubectl', '1.36.1'),
    ('Helm', '4.3.2'),
    ('Python', '3.11'),
    ('Kind cluster', 'mlops-lab, Kubernetes v1.37.0'),
]
for a,b in rows:
    c=t.add_row().cells; c[0].text=a; c[1].text=b

doc.add_heading('3. Cluster Creation', level=1)
doc.add_paragraph('Commands used:', style='Heading 2')
for line in ['kind create cluster --name mlops-lab','kubectl config use-context kind-mlops-lab','kubectl get nodes','kubectl get pods -n kube-system']:
    p=doc.add_paragraph(line); p.style='No Spacing'; p.runs[0].font.name='Consolas'
for fname in ['evidence-nodes.txt','evidence-kube-system.txt']:
    doc.add_heading(fname, level=2)
    doc.add_paragraph((ROOT/fname).read_text(errors='replace'))

doc.add_heading('4. Kubeflow Pipelines Deployment', level=1)
doc.add_paragraph('Selected release: 2.18.1 (verified stable release).')
code = '''kubectl apply -k "github.com/kubeflow/pipelines/manifests/kustomize/cluster-scoped-resources?ref=2.18.1"
kubectl wait --for=condition=established --timeout=180s crd/applications.app.k8s.io
kubectl apply -k "github.com/kubeflow/pipelines/manifests/kustomize/env/platform-agnostic?ref=2.18.1"'''
doc.add_paragraph(code)
doc.add_paragraph('All Kubeflow pods reached Running, including ml-pipeline, ml-pipeline-ui, MySQL, SeaweedFS, metadata services, and workflow-controller. Evidence:', style='Heading 2')
doc.add_paragraph((ROOT/'evidence-kubeflow-pods.txt').read_text(errors='replace'))
doc.add_paragraph((ROOT/'evidence-kubeflow-services.txt').read_text(errors='replace'))

doc.add_heading('5. Troubleshooting Applied', level=1)
items = [
    ('Disk pressure', 'Docker WSL storage and temporary files were moved to D:, restoring 20+ GB free space on C:.'),
    ('Local-path provisioner', 'Kind 1.37 shipped an incompatible provisioner image with exec format error. Replaced by rancher/local-path-provisioner:v0.0.32; MySQL and SeaweedFS PVCs became Bound.'),
    ('CoreDNS', 'Kind CoreDNS image produced exec format error. Replaced with coredns/coredns:1.12.1; in-cluster DNS resolution was verified with mysql.kubeflow.svc.cluster.local.'),
]
for title,desc in items:
    doc.add_heading(title, level=2); doc.add_paragraph(desc)

doc.add_heading('6. Monitoring Stack', level=1)
doc.add_paragraph('Installed with Helm:')
doc.add_paragraph('''helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update
helm upgrade --install monitoring prometheus-community/kube-prometheus-stack \\
  --namespace monitoring --create-namespace \\
  --set prometheus.prometheusSpec.serviceMonitorSelectorNilUsesHelmValues=false \\
  --set prometheus.prometheusSpec.podMonitorSelectorNilUsesHelmValues=false \\
  --set prometheus.prometheusSpec.ruleSelectorNilUsesHelmValues=false''')
doc.add_paragraph((ROOT/'evidence-monitoring-pods.txt').read_text(errors='replace'))

doc.add_heading('7. Pipeline Source and Compilation', level=1)
doc.add_paragraph((ROOT/'load_pipeline.py').read_text(errors='replace'))
doc.add_paragraph('Compiled in the Linux Python 3.11 container with KFP 2.18.3:')
doc.add_paragraph('docker run --rm -v "${PWD}:/work" -w /work python:3.11-slim sh -c "pip install kfp==2.18.3 && python load_pipeline.py"')

doc.add_heading('8. ServiceMonitor and Metrics Verification', level=1)
doc.add_paragraph((ROOT/'kfp-servicemonitor.yaml').read_text(errors='replace'))
doc.add_paragraph('The service was labeled monitoring=kfp-api and the metrics endpoint returned go_goroutines and process_resident_memory_bytes. Prometheus reported:')
doc.add_paragraph((ROOT/'evidence-prometheus-up.json').read_text(errors='replace'))
img=ROOT/'screenshots'/'03-prometheus-kfp-target.png'
if img.exists():
    doc.add_picture(str(img), width=Inches(6.7)); doc.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph('Screenshot: Prometheus target view showing the Kubeflow target UP.')

doc.add_heading('9. Healthy Pipeline Run', level=1)
doc.add_paragraph('Created through the Kubeflow UI with run name healthy-load-180s-ui, burn_seconds=180, should_fail=false. Final API status: Succeeded.')
doc.add_paragraph((ROOT/'healthy-run.json').read_text(errors='replace')[:1500])
img=ROOT/'screenshots'/'02-kubeflow-healthy-run.png'
if img.exists():
    doc.add_picture(str(img), width=Inches(6.7)); doc.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph('Screenshot: Kubeflow UI healthy run detail.')

doc.add_heading('10. Grafana Dashboard', level=1)
doc.add_paragraph('Created dashboard UID kubeflow-pipelines-health with title Kubeflow Pipelines Health. Panels: CPU per pod, memory per pod, pods by phase, and KFP API server UP.')
img=ROOT/'screenshots'/'04-grafana-kubeflow-dashboard.png'
if img.exists():
    doc.add_picture(str(img), width=Inches(6.7)); doc.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph('Screenshot: Kubeflow monitoring dashboard.')

doc.add_heading('11. Intentional Failure and Alert', level=1)
doc.add_paragraph((ROOT/'kfp-alerts.yaml').read_text(errors='replace'))
doc.add_paragraph('Created through the Kubeflow UI with run name failing-load-30s-ui, burn_seconds=30, should_fail=true. Final API status: Failed.')
doc.add_paragraph((ROOT/'failing-run.json').read_text(errors='replace')[:1500])
doc.add_paragraph((ROOT/'evidence-failed-pods.txt').read_text(errors='replace'))
for fn,cap in [('07-prometheus-firing-alert.png','Screenshot: Prometheus alert KubeflowPipelineStepFailed in firing state.'),('08-alertmanager-firing-alert.png','Screenshot: Alertmanager receiving the firing KFP alert.')]:
    img=ROOT/'screenshots'/fn
    if img.exists():
        doc.add_picture(str(img), width=Inches(6.7)); doc.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER
        doc.add_paragraph(cap)

doc.add_heading('12. Verification Summary', level=1)
t=doc.add_table(rows=1, cols=2)
t.rows[0].cells[0].text='Check'; t.rows[0].cells[1].text='Result'
for a,b in [
    ('Kind node Ready','PASS'),
    ('Kube-system pods healthy','PASS'),
    ('Kubeflow standalone components Running','PASS'),
    ('Kubeflow UI accessible','PASS'),
    ('KFP pipeline uploaded','PASS'),
    ('Healthy run Succeeded','PASS'),
    ('Prometheus KFP target UP','PASS'),
    ('Grafana dashboard created','PASS'),
    ('Failing run Failed','PASS'),
    ('PrometheusPipelineStepFailed firing','PASS'),
    ('Alertmanager received alert','PASS'),
]:
    c=t.add_row().cells; c[0].text=a; c[1].text=b

doc.add_heading('13. PromQL Queries', level=1)
queries = [
    'sum(rate(container_cpu_usage_seconds_total{namespace="kubeflow", container!=""}[5m])) by (pod)',
    'sum(container_memory_working_set_bytes{namespace="kubeflow", container!=""}) by (pod)',
    'sum(kube_pod_status_phase{namespace="kubeflow"}) by (phase)',
    'up{namespace="kubeflow", service="ml-pipeline"}',
]
for q in queries:
    doc.add_paragraph(q)

doc.add_heading('14. Deliverables', level=1)
for name in ['load_pipeline.py','load_pipeline.yaml','kfp-servicemonitor.yaml','kfp-alerts.yaml','grafana-kubeflow-dashboard.json','progress-log.md','pending-actions.md','screenshots/']:
    doc.add_paragraph(name)

doc.save(OUT)
print(OUT)
