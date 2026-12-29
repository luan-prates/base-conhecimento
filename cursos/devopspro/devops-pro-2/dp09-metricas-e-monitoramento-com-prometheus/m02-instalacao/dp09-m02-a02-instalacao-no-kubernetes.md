---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Métricas e monitoramento com Prometheus"
modulo: "Instalação"
aula: 2
titulo: "Instalação no Kubernetes"
duracao: "23:52"
status: transcrita
conteudo_id: 218
video_id: "86e07abf-2b9d-4c43-8159-b31398c48ce4"
temas: []
---

# Instalação no Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Métricas e monitoramento com Prometheus](../dp09-metricas-e-monitoramento-com-prometheus.md) › [Instalação](dp09-m02-instalacao.md)

← [Instalação no Docker](../m02-instalacao/dp09-m02-a01-instalacao-no-docker.md) · [PromQL](../m03-consultando-as-metricas/dp09-m03-a01-promql.md) →

## Conteúdo

```yaml
---
# Source: prometheus/charts/kube-state-metrics/templates/serviceaccount.yaml
apiVersion: v1
kind: ServiceAccount
automountServiceAccountToken: true
metadata:
  labels:
    helm.sh/chart: kube-state-metrics-5.25.1
    app.kubernetes.io/managed-by: Helm
    app.kubernetes.io/component: metrics
    app.kubernetes.io/part-of: kube-state-metrics
    app.kubernetes.io/name: kube-state-metrics
    app.kubernetes.io/instance: prometheus
    app.kubernetes.io/version: "2.13.0"
  name: prometheus-kube-state-metrics
  namespace: default
---
# Source: prometheus/charts/prometheus-node-exporter/templates/serviceaccount.yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: prometheus-prometheus-node-exporter
  namespace: default
  labels:
    helm.sh/chart: prometheus-node-exporter-4.37.1
    app.kubernetes.io/managed-by: Helm
    app.kubernetes.io/component: metrics
    app.kubernetes.io/part-of: prometheus-node-exporter
    app.kubernetes.io/name: prometheus-node-exporter
    app.kubernetes.io/instance: prometheus
    app.kubernetes.io/version: "1.8.2"
automountServiceAccountToken: false
---
# Source: prometheus/templates/serviceaccount.yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  labels:
    app.kubernetes.io/component: server
    app.kubernetes.io/name: prometheus
    app.kubernetes.io/instance: prometheus
    app.kubernetes.io/version: v2.54.0
    helm.sh/chart: prometheus-25.26.0
    app.kubernetes.io/managed-by: Helm
    app.kubernetes.io/part-of: prometheus
  name: prometheus-server
  namespace: default
  annotations:
    {}
---
# Source: prometheus/templates/cm.yaml
apiVersion: v1
kind: ConfigMap
metadata:
  labels:
    app.kubernetes.io/component: server
    app.kubernetes.io/name: prometheus
    app.kubernetes.io/instance: prometheus
    app.kubernetes.io/version: v2.54.0
    helm.sh/chart: prometheus-25.26.0
    app.kubernetes.io/managed-by: Helm
    app.kubernetes.io/part-of: prometheus
  name: prometheus-server
  namespace: default
data:
  allow-snippet-annotations: "false"
  alerting_rules.yml: |
    {}
  alerts: |
    {}
  prometheus.yml: |
    global:
      evaluation_interval: 1m
      scrape_interval: 1m
      scrape_timeout: 10s
    rule_files:
    - /etc/config/recording_rules.yml
    - /etc/config/alerting_rules.yml
    - /etc/config/rules
    - /etc/config/alerts
    scrape_configs:
    - job_name: prometheus
      static_configs:
      - targets:
        - localhost:9090
    - bearer_token_file: /var/run/secrets/kubernetes.io/serviceaccount/token
      job_name: kubernetes-apiservers
      kubernetes_sd_configs:
      - role: endpoints
      relabel_configs:
      - action: keep
        regex: default;kubernetes;https
        source_labels:
        - __meta_kubernetes_namespace
        - __meta_kubernetes_service_name
        - __meta_kubernetes_endpoint_port_name
      scheme: https
      tls_config:
        ca_file: /var/run/secrets/kubernetes.io/serviceaccount/ca.crt
        insecure_skip_verify: true
    - bearer_token_file: /var/run/secrets/kubernetes.io/serviceaccount/token
      job_name: kubernetes-nodes
      kubernetes_sd_configs:
      - role: node
      relabel_configs:
      - action: labelmap
        regex: __meta_kubernetes_node_label_(.+)
      - replacement: kubernetes.default.svc:443
        target_label: __address__
      - regex: (.+)
        replacement: /api/v1/nodes/$1/proxy/metrics
        source_labels:
        - __meta_kubernetes_node_name
        target_label: __metrics_path__
      scheme: https
      tls_config:
        ca_file: /var/run/secrets/kubernetes.io/serviceaccount/ca.crt
        insecure_skip_verify: true
    - bearer_token_file: /var/run/secrets/kubernetes.io/serviceaccount/token
      job_name: kubernetes-nodes-cadvisor
      kubernetes_sd_configs:
      - role: node
      relabel_configs:
      - action: labelmap
        regex: __meta_kubernetes_node_label_(.+)
      - replacement: kubernetes.default.svc:443
        target_label: __address__
      - regex: (.+)
        replacement: /api/v1/nodes/$1/proxy/metrics/cadvisor
        source_labels:
        - __meta_kubernetes_node_name
        target_label: __metrics_path__
      scheme: https
      tls_config:
        ca_file: /var/run/secrets/kubernetes.io/serviceaccount/ca.crt
        insecure_skip_verify: true
    - honor_labels: true
      job_name: kubernetes-service-endpoints
      kubernetes_sd_configs:
      - role: endpoints
      relabel_configs:
      - action: keep
        regex: true
        source_labels:
        - __meta_kubernetes_service_annotation_prometheus_io_scrape
      - action: drop
        regex: true
        source_labels:
        - __meta_kubernetes_service_annotation_prometheus_io_scrape_slow
      - action: replace
        regex: (https?)
        source_labels:
        - __meta_kubernetes_service_annotation_prometheus_io_scheme
        target_label: __scheme__
      - action: replace
        regex: (.+)
        source_labels:
        - __meta_kubernetes_service_annotation_prometheus_io_path
        target_label: __metrics_path__
      - action: replace
        regex: (.+?)(?::\d+)?;(\d+)
        replacement: $1:$2
        source_labels:
        - __address__
        - __meta_kubernetes_service_annotation_prometheus_io_port
        target_label: __address__
      - action: labelmap
        regex: __meta_kubernetes_service_annotation_prometheus_io_param_(.+)
        replacement: __param_$1
      - action: labelmap
        regex: __meta_kubernetes_service_label_(.+)
      - action: replace
        source_labels:
        - __meta_kubernetes_namespace
        target_label: namespace
      - action: replace
        source_labels:
        - __meta_kubernetes_service_name
        target_label: service
      - action: replace
        source_labels:
        - __meta_kubernetes_pod_node_name
        target_label: node
    - honor_labels: true
      job_name: kubernetes-service-endpoints-slow
      kubernetes_sd_configs:
      - role: endpoints
      relabel_configs:
      - action: keep
        regex: true
        source_labels:
        - __meta_kubernetes_service_annotation_prometheus_io_scrape_slow
      - action: replace
        regex: (https?)
        source_labels:
        - __meta_kubernetes_service_annotation_prometheus_io_scheme
        target_label: __scheme__
      - action: replace
        regex: (.+)
        source_labels:
        - __meta_kubernetes_service_annotation_prometheus_io_path
        target_label: __metrics_path__
      - action: replace
        regex: (.+?)(?::\d+)?;(\d+)
        replacement: $1:$2
        source_labels:
        - __address__
        - __meta_kubernetes_service_annotation_prometheus_io_port
        target_label: __address__
      - action: labelmap
        regex: __meta_kubernetes_service_annotation_prometheus_io_param_(.+)
        replacement: __param_$1
      - action: labelmap
        regex: __meta_kubernetes_service_label_(.+)
      - action: replace
        source_labels:
        - __meta_kubernetes_namespace
        target_label: namespace
      - action: replace
        source_labels:
        - __meta_kubernetes_service_name
        target_label: service
      - action: replace
        source_labels:
        - __meta_kubernetes_pod_node_name
        target_label: node
      scrape_interval: 5m
      scrape_timeout: 30s
    - honor_labels: true
      job_name: prometheus-pushgateway
      kubernetes_sd_configs:
      - role: service
      relabel_configs:
      - action: keep
        regex: pushgateway
        source_labels:
        - __meta_kubernetes_service_annotation_prometheus_io_probe
    - honor_labels: true
      job_name: kubernetes-services
      kubernetes_sd_configs:
      - role: service
      metrics_path: /probe
      params:
        module:
        - http_2xx
      relabel_configs:
      - action: keep
        regex: true
        source_labels:
        - __meta_kubernetes_service_annotation_prometheus_io_probe
      - source_labels:
        - __address__
        target_label: __param_target
      - replacement: blackbox
        target_label: __address__
      - source_labels:
        - __param_target
        target_label: instance
      - action: labelmap
        regex: __meta_kubernetes_service_label_(.+)
      - source_labels:
        - __meta_kubernetes_namespace
        target_label: namespace
      - source_labels:
        - __meta_kubernetes_service_name
        target_label: service
    - honor_labels: true
      job_name: kubernetes-pods
      kubernetes_sd_configs:
      - role: pod
      relabel_configs:
      - action: keep
        regex: true
        source_labels:
        - __meta_kubernetes_pod_annotation_prometheus_io_scrape
      - action: drop
        regex: true
        source_labels:
        - __meta_kubernetes_pod_annotation_prometheus_io_scrape_slow
      - action: replace
        regex: (https?)
        source_labels:
        - __meta_kubernetes_pod_annotation_prometheus_io_scheme
        target_label: __scheme__
      - action: replace
        regex: (.+)
        source_labels:
        - __meta_kubernetes_pod_annotation_prometheus_io_path
        target_label: __metrics_path__
      - action: replace
        regex: (\d+);(([A-Fa-f0-9]{1,4}::?){1,7}[A-Fa-f0-9]{1,4})
        replacement: '[$2]:$1'
        source_labels:
        - __meta_kubernetes_pod_annotation_prometheus_io_port
        - __meta_kubernetes_pod_ip
        target_label: __address__
      - action: replace
        regex: (\d+);((([0-9]+?)(\.|$)){4})
        replacement: $2:$1
        source_labels:
        - __meta_kubernetes_pod_annotation_prometheus_io_port
        - __meta_kubernetes_pod_ip
        target_label: __address__
      - action: labelmap
        regex: __meta_kubernetes_pod_annotation_prometheus_io_param_(.+)
        replacement: __param_$1
      - action: labelmap
        regex: __meta_kubernetes_pod_label_(.+)
      - action: replace
        source_labels:
        - __meta_kubernetes_namespace
        target_label: namespace
      - action: replace
        source_labels:
        - __meta_kubernetes_pod_name
        target_label: pod
      - action: drop
        regex: Pending|Succeeded|Failed|Completed
        source_labels:
        - __meta_kubernetes_pod_phase
      - action: replace
        source_labels:
        - __meta_kubernetes_pod_node_name
        target_label: node
    - honor_labels: true
      job_name: kubernetes-pods-slow
      kubernetes_sd_configs:
      - role: pod
      relabel_configs:
      - action: keep
        regex: true
        source_labels:
        - __meta_kubernetes_pod_annotation_prometheus_io_scrape_slow
      - action: replace
        regex: (https?)
        source_labels:
        - __meta_kubernetes_pod_annotation_prometheus_io_scheme
        target_label: __scheme__
      - action: replace
        regex: (.+)
        source_labels:
        - __meta_kubernetes_pod_annotation_prometheus_io_path
        target_label: __metrics_path__
      - action: replace
        regex: (\d+);(([A-Fa-f0-9]{1,4}::?){1,7}[A-Fa-f0-9]{1,4})
        replacement: '[$2]:$1'
        source_labels:
        - __meta_kubernetes_pod_annotation_prometheus_io_port
        - __meta_kubernetes_pod_ip
        target_label: __address__
      - action: replace
        regex: (\d+);((([0-9]+?)(\.|$)){4})
        replacement: $2:$1
        source_labels:
        - __meta_kubernetes_pod_annotation_prometheus_io_port
        - __meta_kubernetes_pod_ip
        target_label: __address__
      - action: labelmap
        regex: __meta_kubernetes_pod_annotation_prometheus_io_param_(.+)
        replacement: __param_$1
      - action: labelmap
        regex: __meta_kubernetes_pod_label_(.+)
      - action: replace
        source_labels:
        - __meta_kubernetes_namespace
        target_label: namespace
      - action: replace
        source_labels:
        - __meta_kubernetes_pod_name
        target_label: pod
      - action: drop
        regex: Pending|Succeeded|Failed|Completed
        source_labels:
        - __meta_kubernetes_pod_phase
      - action: replace
        source_labels:
        - __meta_kubernetes_pod_node_name
        target_label: node
      scrape_interval: 5m
      scrape_timeout: 30s
  recording_rules.yml: |
    {}
  rules: |
    {}
---
# Source: prometheus/charts/kube-state-metrics/templates/role.yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  labels:
    helm.sh/chart: kube-state-metrics-5.25.1
    app.kubernetes.io/managed-by: Helm
    app.kubernetes.io/component: metrics
    app.kubernetes.io/part-of: kube-state-metrics
    app.kubernetes.io/name: kube-state-metrics
    app.kubernetes.io/instance: prometheus
    app.kubernetes.io/version: "2.13.0"
  name: prometheus-kube-state-metrics
rules:

- apiGroups: ["certificates.k8s.io"]
  resources:
  - certificatesigningrequests
  verbs: ["list", "watch"]

- apiGroups: [""]
  resources:
  - configmaps
  verbs: ["list", "watch"]

- apiGroups: ["batch"]
  resources:
  - cronjobs
  verbs: ["list", "watch"]

- apiGroups: ["extensions", "apps"]
  resources:
  - daemonsets
  verbs: ["list", "watch"]

- apiGroups: ["extensions", "apps"]
  resources:
  - deployments
  verbs: ["list", "watch"]

- apiGroups: [""]
  resources:
  - endpoints
  verbs: ["list", "watch"]

- apiGroups: ["autoscaling"]
  resources:
  - horizontalpodautoscalers
  verbs: ["list", "watch"]

- apiGroups: ["extensions", "networking.k8s.io"]
  resources:
  - ingresses
  verbs: ["list", "watch"]

- apiGroups: ["batch"]
  resources:
  - jobs
  verbs: ["list", "watch"]

- apiGroups: ["coordination.k8s.io"]
  resources:
  - leases
  verbs: ["list", "watch"]

- apiGroups: [""]
  resources:
  - limitranges
  verbs: ["list", "watch"]

- apiGroups: ["admissionregistration.k8s.io"]
  resources:
    - mutatingwebhookconfigurations
  verbs: ["list", "watch"]

- apiGroups: [""]
  resources:
  - namespaces
  verbs: ["list", "watch"]

- apiGroups: ["networking.k8s.io"]
  resources:
  - networkpolicies
  verbs: ["list", "watch"]

- apiGroups: [""]
  resources:
  - nodes
  verbs: ["list", "watch"]

- apiGroups: [""]
  resources:
  - persistentvolumeclaims
  verbs: ["list", "watch"]

- apiGroups: [""]
  resources:
  - persistentvolumes
  verbs: ["list", "watch"]

- apiGroups: ["policy"]
  resources:
    - poddisruptionbudgets
  verbs: ["list", "watch"]

- apiGroups: [""]
  resources:
  - pods
  verbs: ["list", "watch"]

- apiGroups: ["extensions", "apps"]
  resources:
  - replicasets
  verbs: ["list", "watch"]

- apiGroups: [""]
  resources:
  - replicationcontrollers
  verbs: ["list", "watch"]

- apiGroups: [""]
  resources:
  - resourcequotas
  verbs: ["list", "watch"]

- apiGroups: [""]
  resources:
  - secrets
  verbs: ["list", "watch"]

- apiGroups: [""]
  resources:
  - services
  verbs: ["list", "watch"]

- apiGroups: ["apps"]
  resources:
  - statefulsets
  verbs: ["list", "watch"]

- apiGroups: ["storage.k8s.io"]
  resources:
    - storageclasses
  verbs: ["list", "watch"]

- apiGroups: ["admissionregistration.k8s.io"]
  resources:
    - validatingwebhookconfigurations
  verbs: ["list", "watch"]

- apiGroups: ["storage.k8s.io"]
  resources:
    - volumeattachments
  verbs: ["list", "watch"]
---
# Source: prometheus/templates/clusterrole.yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  labels:
    app.kubernetes.io/component: server
    app.kubernetes.io/name: prometheus
    app.kubernetes.io/instance: prometheus
    app.kubernetes.io/version: v2.54.0
    helm.sh/chart: prometheus-25.26.0
    app.kubernetes.io/managed-by: Helm
    app.kubernetes.io/part-of: prometheus
  name: prometheus-server
rules:
  - apiGroups:
      - ""
    resources:
      - nodes
      - nodes/proxy
      - nodes/metrics
      - services
      - endpoints
      - pods
      - ingresses
      - configmaps
    verbs:
      - get
      - list
      - watch
  - apiGroups:
      - "extensions"
      - "networking.k8s.io"
    resources:
      - ingresses/status
      - ingresses
    verbs:
      - get
      - list
      - watch
  - apiGroups:
      - "discovery.k8s.io"
    resources:
      - endpointslices
    verbs:
      - get
      - list
      - watch
  - nonResourceURLs:
      - "/metrics"
    verbs:
      - get
---
# Source: prometheus/charts/kube-state-metrics/templates/clusterrolebinding.yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  labels:
    helm.sh/chart: kube-state-metrics-5.25.1
    app.kubernetes.io/managed-by: Helm
    app.kubernetes.io/component: metrics
    app.kubernetes.io/part-of: kube-state-metrics
    app.kubernetes.io/name: kube-state-metrics
    app.kubernetes.io/instance: prometheus
    app.kubernetes.io/version: "2.13.0"
  name: prometheus-kube-state-metrics
roleRef:
  apiGroup: rbac.authorization.k8s.io
  kind: ClusterRole
  name: prometheus-kube-state-metrics
subjects:
- kind: ServiceAccount
  name: prometheus-kube-state-metrics
  namespace: default
---
# Source: prometheus/templates/clusterrolebinding.yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  labels:
    app.kubernetes.io/component: server
    app.kubernetes.io/name: prometheus
    app.kubernetes.io/instance: prometheus
    app.kubernetes.io/version: v2.54.0
    helm.sh/chart: prometheus-25.26.0
    app.kubernetes.io/managed-by: Helm
    app.kubernetes.io/part-of: prometheus
  name: prometheus-server
subjects:
  - kind: ServiceAccount
    name: prometheus-server
    namespace: default
roleRef:
  apiGroup: rbac.authorization.k8s.io
  kind: ClusterRole
  name: prometheus-server
---
# Source: prometheus/charts/kube-state-metrics/templates/service.yaml
apiVersion: v1
kind: Service
metadata:
  name: prometheus-kube-state-metrics
  namespace: default
  labels:
    helm.sh/chart: kube-state-metrics-5.25.1
    app.kubernetes.io/managed-by: Helm
    app.kubernetes.io/component: metrics
    app.kubernetes.io/part-of: kube-state-metrics
    app.kubernetes.io/name: kube-state-metrics
    app.kubernetes.io/instance: prometheus
    app.kubernetes.io/version: "2.13.0"
  annotations:
    prometheus.io/scrape: 'true'
spec:
  type: "ClusterIP"
  ports:
  - name: "http"
    protocol: TCP
    port: 8080
    targetPort: 8080

  selector:
    app.kubernetes.io/name: kube-state-metrics
    app.kubernetes.io/instance: prometheus
---
# Source: prometheus/charts/prometheus-node-exporter/templates/service.yaml
apiVersion: v1
kind: Service
metadata:
  name: prometheus-prometheus-node-exporter
  namespace: default
  labels:
    helm.sh/chart: prometheus-node-exporter-4.37.1
    app.kubernetes.io/managed-by: Helm
    app.kubernetes.io/component: metrics
    app.kubernetes.io/part-of: prometheus-node-exporter
    app.kubernetes.io/name: prometheus-node-exporter
    app.kubernetes.io/instance: prometheus
    app.kubernetes.io/version: "1.8.2"
  annotations:
    prometheus.io/scrape: "true"
spec:
  type: ClusterIP
  ports:
    - port: 9100
      targetPort: 9100
      protocol: TCP
      name: metrics
  selector:
    app.kubernetes.io/name: prometheus-node-exporter
    app.kubernetes.io/instance: prometheus
---
# Source: prometheus/templates/service.yaml
apiVersion: v1
kind: Service
metadata:
  labels:
    app.kubernetes.io/component: server
    app.kubernetes.io/name: prometheus
    app.kubernetes.io/instance: prometheus
    app.kubernetes.io/version: v2.54.0
    helm.sh/chart: prometheus-25.26.0
    app.kubernetes.io/managed-by: Helm
    app.kubernetes.io/part-of: prometheus
  name: prometheus-server
  namespace: default
spec:
  ports:
    - name: http
      port: 80
      protocol: TCP
      targetPort: 9090
  selector:
    app.kubernetes.io/component: server
    app.kubernetes.io/name: prometheus
    app.kubernetes.io/instance: prometheus
  sessionAffinity: None
  type: "LoadBalancer"
---
# Source: prometheus/charts/prometheus-node-exporter/templates/daemonset.yaml
apiVersion: apps/v1
kind: DaemonSet
metadata:
  name: prometheus-prometheus-node-exporter
  namespace: default
  labels:
    helm.sh/chart: prometheus-node-exporter-4.37.1
    app.kubernetes.io/managed-by: Helm
    app.kubernetes.io/component: metrics
    app.kubernetes.io/part-of: prometheus-node-exporter
    app.kubernetes.io/name: prometheus-node-exporter
    app.kubernetes.io/instance: prometheus
    app.kubernetes.io/version: "1.8.2"
spec:
  selector:
    matchLabels:
      app.kubernetes.io/name: prometheus-node-exporter
      app.kubernetes.io/instance: prometheus
  revisionHistoryLimit: 10
  updateStrategy:
    rollingUpdate:
      maxUnavailable: 1
    type: RollingUpdate
  template:
    metadata:
      annotations:
        cluster-autoscaler.kubernetes.io/safe-to-evict: "true"
      labels:
        helm.sh/chart: prometheus-node-exporter-4.37.1
        app.kubernetes.io/managed-by: Helm
        app.kubernetes.io/component: metrics
        app.kubernetes.io/part-of: prometheus-node-exporter
        app.kubernetes.io/name: prometheus-node-exporter
        app.kubernetes.io/instance: prometheus
        app.kubernetes.io/version: "1.8.2"
    spec:
      automountServiceAccountToken: false
      securityContext:
        fsGroup: 65534
        runAsGroup: 65534
        runAsNonRoot: true
        runAsUser: 65534
      serviceAccountName: prometheus-prometheus-node-exporter
      containers:
        - name: node-exporter
          image: quay.io/prometheus/node-exporter:v1.9.1
          imagePullPolicy: IfNotPresent
          args:
            - --path.procfs=/host/proc
            - --path.sysfs=/host/sys
            - --path.rootfs=/host/root
            - --path.udev.data=/host/root/run/udev/data
            - --web.listen-address=[$(HOST_IP)]:9100
          securityContext:
            allowPrivilegeEscalation: false
            readOnlyRootFilesystem: true
          env:
            - name: HOST_IP
              value: 0.0.0.0
          ports:
            - name: metrics
              containerPort: 9100
              protocol: TCP
          livenessProbe:
            failureThreshold: 3
            httpGet:
              httpHeaders:
              path: /
              port: 9100
              scheme: HTTP
            initialDelaySeconds: 0
            periodSeconds: 10
            successThreshold: 1
            timeoutSeconds: 1
          readinessProbe:
            failureThreshold: 3
            httpGet:
              httpHeaders:
              path: /
              port: 9100
              scheme: HTTP
            initialDelaySeconds: 0
            periodSeconds: 10
            successThreshold: 1
            timeoutSeconds: 1
          volumeMounts:
            - name: proc
              mountPath: /host/proc
              readOnly:  true
            - name: sys
              mountPath: /host/sys
              readOnly: true
            - name: root
              mountPath: /host/root
              mountPropagation: HostToContainer
              readOnly: true
      hostNetwork: true
      hostPID: true
      nodeSelector:
        kubernetes.io/os: linux
      tolerations:
        - effect: NoSchedule
          operator: Exists
      volumes:
        - name: proc
          hostPath:
            path: /proc
        - name: sys
          hostPath:
            path: /sys
        - name: root
          hostPath:
            path: /
---
# Source: prometheus/charts/kube-state-metrics/templates/deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: prometheus-kube-state-metrics
  namespace: default
  labels:
    helm.sh/chart: kube-state-metrics-5.25.1
    app.kubernetes.io/managed-by: Helm
    app.kubernetes.io/component: metrics
    app.kubernetes.io/part-of: kube-state-metrics
    app.kubernetes.io/name: kube-state-metrics
    app.kubernetes.io/instance: prometheus
    app.kubernetes.io/version: "2.13.0"
spec:
  selector:
    matchLabels:
      app.kubernetes.io/name: kube-state-metrics
      app.kubernetes.io/instance: prometheus
  replicas: 1
  strategy:
    type: RollingUpdate
  revisionHistoryLimit: 10
  template:
    metadata:
      labels:
        helm.sh/chart: kube-state-metrics-5.25.1
        app.kubernetes.io/managed-by: Helm
        app.kubernetes.io/component: metrics
        app.kubernetes.io/part-of: kube-state-metrics
        app.kubernetes.io/name: kube-state-metrics
        app.kubernetes.io/instance: prometheus
        app.kubernetes.io/version: "2.13.0"
    spec:
      automountServiceAccountToken: true
      hostNetwork: false
      serviceAccountName: prometheus-kube-state-metrics
      securityContext:
        fsGroup: 65534
        runAsGroup: 65534
        runAsNonRoot: true
        runAsUser: 65534
        seccompProfile:
          type: RuntimeDefault
      containers:
      - name: kube-state-metrics
        args:
        - --port=8080
        - --resources=certificatesigningrequests,configmaps,cronjobs,daemonsets,deployments,endpoints,horizontalpodautoscalers,ingresses,jobs,leases,limitranges,mutatingwebhookconfigurations,namespaces,networkpolicies,nodes,persistentvolumeclaims,persistentvolumes,poddisruptionbudgets,pods,replicasets,replicationcontrollers,resourcequotas,secrets,services,statefulsets,storageclasses,validatingwebhookconfigurations,volumeattachments
        imagePullPolicy: IfNotPresent
        image: registry.k8s.io/kube-state-metrics/kube-state-metrics:v2.15.0
        ports:
        - containerPort: 8080
          name: "http"
        livenessProbe:
          failureThreshold: 3
          httpGet:
            httpHeaders:
            path: /livez
            port: 8080
            scheme: HTTP
          initialDelaySeconds: 5
          periodSeconds: 10
          successThreshold: 1
          timeoutSeconds: 5
        readinessProbe:
          failureThreshold: 3
          httpGet:
            httpHeaders:
            path: /readyz
            port: 8080
            scheme: HTTP
          initialDelaySeconds: 5
          periodSeconds: 10
          successThreshold: 1
          timeoutSeconds: 5
        resources:
          {}
        securityContext:
          allowPrivilegeEscalation: false
          capabilities:
            drop:
            - ALL
          readOnlyRootFilesystem: true
---
# Source: prometheus/templates/deploy.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app.kubernetes.io/component: server
    app.kubernetes.io/name: prometheus
    app.kubernetes.io/instance: prometheus
    app.kubernetes.io/version: v2.54.0
    helm.sh/chart: prometheus-25.26.0
    app.kubernetes.io/managed-by: Helm
    app.kubernetes.io/part-of: prometheus
  name: prometheus-server
  namespace: default
spec:
  selector:
    matchLabels:
      app.kubernetes.io/component: server
      app.kubernetes.io/name: prometheus
      app.kubernetes.io/instance: prometheus
  replicas: 1
  revisionHistoryLimit: 10
  strategy:
    type: Recreate
    rollingUpdate: null
  template:
    metadata:
      labels:
        app.kubernetes.io/component: server
        app.kubernetes.io/name: prometheus
        app.kubernetes.io/instance: prometheus
        app.kubernetes.io/version: v2.54.0
        helm.sh/chart: prometheus-25.26.0
        app.kubernetes.io/managed-by: Helm
        app.kubernetes.io/part-of: prometheus
    spec:
      enableServiceLinks: true
      serviceAccountName: prometheus-server
      containers:
        - name: prometheus-server-configmap-reload
          image: "quay.io/prometheus-operator/prometheus-config-reloader:v0.82.2"
          imagePullPolicy: "IfNotPresent"
          args:
            - --watched-dir=/etc/config
            - --listen-address=0.0.0.0:8080
            - --reload-url=http://127.0.0.1:9090/-/reload
          ports:
            - containerPort: 8080
              name: metrics
          livenessProbe:
            httpGet:
              path: /healthz
              port: metrics
              scheme: HTTP
            initialDelaySeconds: 2
            periodSeconds: 10
          readinessProbe:
            httpGet:
              path: /healthz
              port: metrics
              scheme: HTTP
            periodSeconds: 10
          volumeMounts:
            - name: config-volume
              mountPath: /etc/config
              readOnly: true

        - name: prometheus-server
          image: "quay.io/prometheus/prometheus:v3.3.1"
          imagePullPolicy: "IfNotPresent"
          args:
            - --storage.tsdb.retention.time=15d
            - --config.file=/etc/config/prometheus.yml
            - --storage.tsdb.path=/data
            - --web.console.libraries=/etc/prometheus/console_libraries
            - --web.console.templates=/etc/prometheus/consoles
            - --web.enable-lifecycle
          ports:
            - containerPort: 9090
          readinessProbe:
            httpGet:
              path: /-/ready
              port: 9090
              scheme: HTTP
            initialDelaySeconds: 30
            periodSeconds: 5
            timeoutSeconds: 4
            failureThreshold: 3
            successThreshold: 1
          livenessProbe:
            httpGet:
              path: /-/healthy
              port: 9090
              scheme: HTTP
            initialDelaySeconds: 30
            periodSeconds: 15
            timeoutSeconds: 10
            failureThreshold: 3
            successThreshold: 1
          volumeMounts:
            - name: config-volume
              mountPath: /etc/config
            - name: storage-volume
              mountPath: /data
              subPath: ""
      dnsPolicy: ClusterFirst
      securityContext:
        fsGroup: 65534
        runAsGroup: 65534
        runAsNonRoot: true
        runAsUser: 65534
      terminationGracePeriodSeconds: 300
      volumes:
        - name: config-volume
          configMap:
            name: prometheus-server
        - name: storage-volume
          emptyDir:
            {}
---
# Source: grafana/templates/serviceaccount.yaml
apiVersion: v1
kind: ServiceAccount
automountServiceAccountToken: false
metadata:
  labels:
    helm.sh/chart: grafana-8.5.11
    app.kubernetes.io/name: grafana
    app.kubernetes.io/instance: grafana
    app.kubernetes.io/version: "11.3.0"
    app.kubernetes.io/managed-by: Helm
  name: grafana
  namespace: default
---
# Source: grafana/templates/secret.yaml
apiVersion: v1
kind: Secret
metadata:
  name: grafana
  namespace: default
  labels:
    helm.sh/chart: grafana-8.5.11
    app.kubernetes.io/name: grafana
    app.kubernetes.io/instance: grafana
    app.kubernetes.io/version: "11.3.0"
    app.kubernetes.io/managed-by: Helm
type: Opaque
data:

  admin-user: "YWRtaW4="
  admin-password: "bWFhTVBBMUZ0ZlBaZkUwS3dyZnRFSFYwMjVXbnV2N1d5WWRtMlI0dA=="
  ldap-toml: ""
---
# Source: grafana/templates/configmap.yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: grafana
  namespace: default
  labels:
    helm.sh/chart: grafana-8.5.11
    app.kubernetes.io/name: grafana
    app.kubernetes.io/instance: grafana
    app.kubernetes.io/version: "11.3.0"
    app.kubernetes.io/managed-by: Helm
data:

  grafana.ini: |
    [analytics]
    check_for_updates = true
    [grafana_net]
    url = https://grafana.net
    [log]
    mode = console
    [paths]
    data = /var/lib/grafana/
    logs = /var/log/grafana
    plugins = /var/lib/grafana/plugins
    provisioning = /etc/grafana/provisioning
    [server]
    domain = ''
---
# Source: grafana/templates/clusterrole.yaml
kind: ClusterRole
apiVersion: rbac.authorization.k8s.io/v1
metadata:
  labels:
    helm.sh/chart: grafana-8.5.11
    app.kubernetes.io/name: grafana
    app.kubernetes.io/instance: grafana
    app.kubernetes.io/version: "11.3.0"
    app.kubernetes.io/managed-by: Helm
  name: grafana-clusterrole
rules: []
---
# Source: grafana/templates/clusterrolebinding.yaml
kind: ClusterRoleBinding
apiVersion: rbac.authorization.k8s.io/v1
metadata:
  name: grafana-clusterrolebinding
  labels:
    helm.sh/chart: grafana-8.5.11
    app.kubernetes.io/name: grafana
    app.kubernetes.io/instance: grafana
    app.kubernetes.io/version: "11.3.0"
    app.kubernetes.io/managed-by: Helm
subjects:
  - kind: ServiceAccount
    name: grafana
    namespace: default
roleRef:
  kind: ClusterRole
  name: grafana-clusterrole
  apiGroup: rbac.authorization.k8s.io
---
# Source: grafana/templates/role.yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: grafana
  namespace: default
  labels:
    helm.sh/chart: grafana-8.5.11
    app.kubernetes.io/name: grafana
    app.kubernetes.io/instance: grafana
    app.kubernetes.io/version: "11.3.0"
    app.kubernetes.io/managed-by: Helm
rules: []
---
# Source: grafana/templates/rolebinding.yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: grafana
  namespace: default
  labels:
    helm.sh/chart: grafana-8.5.11
    app.kubernetes.io/name: grafana
    app.kubernetes.io/instance: grafana
    app.kubernetes.io/version: "11.3.0"
    app.kubernetes.io/managed-by: Helm
roleRef:
  apiGroup: rbac.authorization.k8s.io
  kind: Role
  name: grafana
subjects:
- kind: ServiceAccount
  name: grafana
  namespace: default
---
# Source: grafana/templates/service.yaml
apiVersion: v1
kind: Service
metadata:
  name: grafana
  namespace: default
  labels:
    helm.sh/chart: grafana-8.5.11
    app.kubernetes.io/name: grafana
    app.kubernetes.io/instance: grafana
    app.kubernetes.io/version: "11.3.0"
    app.kubernetes.io/managed-by: Helm
spec:
  type: LoadBalancer
  ports:
    - name: service
      port: 80
      protocol: TCP
      targetPort: 3000
  selector:
    app.kubernetes.io/name: grafana
    app.kubernetes.io/instance: grafana
---
# Source: grafana/templates/deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: grafana
  namespace: default
  labels:
    helm.sh/chart: grafana-8.5.11
    app.kubernetes.io/name: grafana
    app.kubernetes.io/instance: grafana
    app.kubernetes.io/version: "11.3.0"
    app.kubernetes.io/managed-by: Helm
spec:
  replicas: 1
  revisionHistoryLimit: 10
  selector:
    matchLabels:
      app.kubernetes.io/name: grafana
      app.kubernetes.io/instance: grafana
  strategy:
    type: RollingUpdate
  template:
    metadata:
      labels:
        app.kubernetes.io/name: grafana
        app.kubernetes.io/instance: grafana
      annotations:
        checksum/config: 0e9cbd0ea8e24e32f7dfca5bab17a2ba05652642f0a09a4882833ae88e4cc4a3
        checksum/sc-dashboard-provider-config: e70bf6a851099d385178a76de9757bb0bef8299da6d8443602590e44f05fdf24
        checksum/secret: e4dd95cb163f3635b163bb90182d0c9c474af8ab6685f9d1c0c4924ec8aa94f6
        kubectl.kubernetes.io/default-container: grafana
    spec:

      serviceAccountName: grafana
      automountServiceAccountToken: true
      securityContext:
        fsGroup: 472
        runAsGroup: 472
        runAsNonRoot: true
        runAsUser: 472
      enableServiceLinks: true
      containers:
        - name: grafana
          image: "docker.io/grafana/grafana:12.0.0"
          imagePullPolicy: IfNotPresent
          securityContext:
            allowPrivilegeEscalation: false
            capabilities:
              drop:
              - ALL
            seccompProfile:
              type: RuntimeDefault
          volumeMounts:
            - name: config
              mountPath: "/etc/grafana/grafana.ini"
              subPath: grafana.ini
            - name: storage
              mountPath: "/var/lib/grafana"
          ports:
            - name: grafana
              containerPort: 3000
              protocol: TCP
            - name: gossip-tcp
              containerPort: 9094
              protocol: TCP
            - name: gossip-udp
              containerPort: 9094
              protocol: UDP
          env:
            - name: POD_IP
              valueFrom:
                fieldRef:
                  fieldPath: status.podIP
            - name: GF_SECURITY_ADMIN_USER
              valueFrom:
                secretKeyRef:
                  name: grafana
                  key: admin-user
            - name: GF_SECURITY_ADMIN_PASSWORD
              valueFrom:
                secretKeyRef:
                  name: grafana
                  key: admin-password
            - name: GF_PATHS_DATA
              value: /var/lib/grafana/
            - name: GF_PATHS_LOGS
              value: /var/log/grafana
            - name: GF_PATHS_PLUGINS
              value: /var/lib/grafana/plugins
            - name: GF_PATHS_PROVISIONING
              value: /etc/grafana/provisioning
          livenessProbe:
            failureThreshold: 10
            httpGet:
              path: /api/health
              port: 3000
            initialDelaySeconds: 60
            timeoutSeconds: 30
          readinessProbe:
            httpGet:
              path: /api/health
              port: 3000
      volumes:
        - name: config
          configMap:
            name: grafana
        - name: storage
          emptyDir: {}
```

## Material complementar

### Código Fonte

Código-fonte completo referente à aula, com todos os exemplos desenvolvidos.

<https://github.com/KubeDev/pedelogo-catalogo-deploy>

### pedelogo-catalogo-deploy

## Transcrição

**[00:00]** Bom, a gente já rodou o Prometheus utilizando o Docker Compose, mas chegou a hora de instalar utilizando o Prometheus no Kubernetes. E no Kubernetes tem algumas diferenças que, como a gente viu, eu tenho ali a coleta de métricas utilizando o mecanismo de Service Discovery do Kubernetes. E eu também preciso coletar as métricas do próprio Kubernetes. E para isso eu vou utilizar a instalação do Prometheus utilizando o Helm. Porque com o Helm ele vai fazer toda essa parte de configuração para mim. E eu só vou parametrizar o que eu preciso em relação ao volume, a índice e esses detalhes particulares ali do meu ambiente. Mas é bom entender que a coleta das métricas utilizando o Prometheus com o Kubernetes é necessário ter o metric server instalado no Kubernetes. Se você ainda não tem instalado no seu cluster, provavelmente ele não vai coletar as métricas e para você ver se ele está com o metric server instalado, você pode executar um kubectl getall no kubesystem e verificar se tem lá o metric server ou até executar o comando kubectl toppods.

**[01:22]** Ali ele vai listar as métricas para você caso ele esteja instalado senão ele não vai funcionar e você vai ter que instalar eu vou colocar o link aí embaixo do projeto para você fazer a instalação do metric server caso precise no seu cluster mas aqui eu já tenho o metric server instalado, inclusive eu vou rodar ele depois. E eu vou utilizar a mesma aplicação que a gente utilizou no Docker Compose, só que com os manifestos do Kubernetes. Vou aplicar esse cara, kubectl apply-f no diretório corrente. Vou passar aqui o "-r", para ele ir recursivo nos diretórios e vai fazer instalação para mim, uma beleza, kubectl get all e vai listar para mim os elementos está lá, está começando a criar, se eu executar aqui kubectl top pod, botar aqui all namespace pra gente ver a métrica de tudo, all namespace, ele está coletando as métricas aqui pra mim ld, cpu, memória, então eu já tenho o metricodo que serve aqui instalado novamente com o guete ele vai estar em tudo pra mim no caso botando tudo no default mesmo aqui já está rodando vamos pegar aqui o ip externo para a gente poder acessar e eu vou pegar aqui um navegador para ver esse cara rodando

**[03:13]** ah tem que botar aqui o barra swagger faz certo que dá certo beleza tá aqui vocês vai listar aqui já para mim beleza tá aqui vocês vai estar aqui já para mim tá listando vamos ver aqui as métricas tá lá tá pegando as métricas também deixa eu dar um zoom beleza porque que eu não posso usar configuração estática aqui no caso do kubernetes porque se eu colocar estática, eu vou ter que colocar o nome do serviço e ele vai ficar sempre pegando as métricas baseadas no serviço aqui nesse caso que eu só tenho uma réplica tudo bem, vai pegar sempre da mesma instância mas se eu escalar esse cara em várias réplicas, com o balanceamento do service eu vou ficar pegando ali as métricas de instâncias réplicas com o balanceamento do service eu vou ficar pegando ali as métricas de instâncias diferentes então preciso utilizar o service discovery do Kubernetes para poder do prometeu com o Kubernetes o service discovery do prometeu com o Kubernetes para poder pegar de todas as instâncias garantir que ele vai pegar de todas as instâncias. Beleza então a gente vai instalar como falei utilizando o Helm. Para utilizar a instalação do Prometheus eu vou entrar aqui em artifact hub e vou procurar para mim aqui o Prometheus. Eu vou utilizar esse aqui ó que é o primeiro que é o Prometheus Community vou entrar aqui e ele tem um manual aqui de instalação explicando como fazer instalação e a gente vai seguir aqui justamente

**[04:54]** esse manual vendo cada passo primeira coisa é pegar esse repositório realme deixa eu pegar aqui em cima e adicionar esse repositório aqui no meu realme local, vou limpar, realme repo list ele não tá aqui eu vou adicionar, coloquei aqui e já adicionou e eu vou executar aqui embaixo, ó, também mostra, ó, o Realme repo update. Aí vai atualizar, beleza, ó, já atualizou aqui a lista de repositórios, tá lá, eu prometi os já posso começar a instalação. Eu vou fazer primeiro uma verificação em relação aos velhos desse chat vai verificar o que que tem ali para poder otimizar então eu vou executar aqui o realme search repo prometeus aqui vai ter uma porrada deixa eu colocar aqui tá ruim de ver aqui ó community prometeus se eu for no manual de instalação ele vai falar justamente esse cara, community prometeus, então é isso que eu vou usar vou até copiar aqui, mas antes como falei eu vou verificar o values para ver se tem alguma coisa

**[06:35]** que eu queira alterar, para isso vem elmi inspect values, ele vai imprimir pra mim na tela ok, vou botar aqui pra ele jogar pra mim um arquivo eml já criou aqui pra mim, eu vou fechar aqui e vou dar uma olhada no que tem então aqui tá pra habilitar o RBC, pode security policy, eu quero eu não vou deixar aqui, quero deixar como tá, e também não vou mexer, eu quero que ele crie, ele inclusive cria ó, pra cada elemento da arquitetura do Prometheus que a gente viu. Então ele pode instalar o server, o node exporter, o node exporter é o que vai coletar as métricas do nó do então, eu vou sempre deixar esse cara e aqui o alert manager. Aqui também pergunta, ó, você quer habilitar o alert manager? Aqui no caso eu vou utilizar falso eu posso colocar tudo caso eu queira isso depende do que eu vou utilizar no caso aqui eu não vou utilizar então vou colocar como falso e vou ignorar que o resto que ele já não vai estar lá mesmo inglês também não vai fazer tal no selector a finite também não vou mexer em nada disso aqui ele pede para configurar o persistente volume no caso aqui do alert manager como não habilitei vou deixar ele configurado para fazer o reload da

**[08:32]** configuração, eu vou deixar, não tem problema nenhum, ele vai sempre fazer o reload para mim, aqui ó alert manager, já tinha colocado alert manager lá em cima, não foi? alert manager, ah tá, aqui é o alert manager e lá embaixo é o config do alert manager então deixa eu ver aqui se é isso mesmo distance, pá pá, eu acho que eu decidi mais NodeExporter, tá certo aqui, Priority Class, Torrevations, certo DNS, foi mais ou menos aqui que eu parei aqui ó, é o Prometheus Server no caso, o Prometheus Server eu vou deixar aí aqui embaixo tem a parte de persistência aqui caso eu quisesse colocar um English aí eu colocaria aqui como true e colocaria aqui o host caso eu fosse utilizar, no caso aqui eu não vou usar vou até voltar aqui pode ir opção beleza aqui no caso ó persistente volume no caso eu vou colocar aqui falso porque eu não vou utilizar o persistente volume do prometeus mas caso ele fosse utilizar e habilitar e pegar um história de classe Então você colocaria aqui ó um clã existente você já tivesse pronto e aqui você tá aí o site e só aqui a letra manager managers não stateful set deixa eu achar a parte aqui de serviço dele

**[10:27]** aqui ó service cluster ip load balancer aí aqui ó eu quero load balancer eu não vou utilizar o cluster ip vou botar um ip direto para acessar, postgator, vou colocar aqui false e tem mais alguma coisa aqui não, tudo certo, cesta do postgator Arrest Manager Files, Server Files, todos esses caras eu vou deixar como default. Eu acho que era isso. Eu acho que é exatamente isso.

**[11:17]** E é que eu não achei mais aquela parte do Arrest Manager. Provavelmente eu fiz algum scroll doido aqui e mostrou alguma coisa que não deveria. Mas enfim, é exatamente isso que eu quero. Agora eu vou abrir aqui e vou fazer aqui a instalação, mas primeiro eu vou criar um namespace novo, kubectl create namespace e vou utilizar aqui, vou botar prometheus vou botar aqui prometheus mesmo criar aqui e vou executar o realm upgrade menos menos install vou criar como prometheus minha release e vou utilizar... deixa eu até copiar esse cara certo vou botar values vai ser aqui o meu values também opa tem que botar aqui também namespace prometeus e aí vai fazer agora instalação para mim beleza aqui instalou o destaque agora o bcp lh pode não tem nada mas o cpr pode aí vai estar aqui pra mim, tudo rodando, deixa eu pegar aqui o service agora, tá aqui o meu IP, vamos dar uma olhada, abrir aqui o browser, certo, abriu para mim oometheus, deixa eu dar um zoom aqui também.

**[13:06]** E agora eu vou justamente lá no Configuration primeiro, para a gente ver o que ele está fazendo. Aí aqui ele já deixou tudo para mim, a coleta com o Job Name Kubernetes Nodes, deixa eu ver se tem mais algum aqui em cima, API Server, o Prometheus, o próprio Prometheus, aqui os nodes com o C-Advisor, o Service Endpoint, então ele está aqui já coletando todas as métricas que eu preciso. Eu vou verificar agora os targets, aí eu vou ter aqui, API server, nodes, C-Advisor, Endpoints e Prometheus. Você percebeu que ele não está coletando aqui nenhum pod, e deveria estar coletando por conta da minha aplicação que já está rodando.

**[14:02]** Isso acontece porque você tem que avisar para o Prometheus, você tem que indicar para o Prometheus que esse seu pod, ele vai ser coletado as métricas dele. Você vai coletar as métricas desse pod que você criou. Para isso, você tem que utilizar annotations. Inclusive, está aqui na documentação também aqui ó tá aqui ó você tem que avisar via a notícia que você vai fazer o scrap daquele pode então eu vou pegar esse cara clicar aqui vou copiar e vou colar lá no meu manifesto adicionando isso lá no pod aqui da minha API ver aqui ó cadê cadê Lembrando que tem que ser no anotations da API? Se você fizer isso no... Ah, tá aqui. Se você fizer isso no do deployment, ele dá erro, ele não vai coletar, você tem que colocar aqui na annotations do pod, certo? Eu vou alterar aqui porque é a porta 80, aqui aqui é o barra mesmo vamos dar só uma olhada aqui ele diz ó igual a o barra e a porta oitenta é só isso só colocar aqui essas que ele vai vai passar a coletar as métricas desse desse pode Vou aplicar isso aqui novamente, kubectl apply-f, aqui o

**[15:50]** diretório corrente, vou só executar aqui o deployment, vou executar tudo de novo, configurou, vou voltar lá, aqui um refresh, vamos dar uma olhada agora, aqui ó, ele já tá pegando aqui do pod, só que ainda tá aqui processando, vamos ver, demora um pouquinho ele começar a carregar agora as métricas do meu pode e o legal é que é o seguinte deixa eu voltar aqui baixar aqui, deixa eu vir aqui na especificação, botar aqui réplicas, botar aqui, vai, 4, 4 réplicas só pra gente ver se tá funcionl, e at pods, a gente vê se está tudo certo, já está criando, vamos só deixar ele criar, já começou a criar aqui, já tem alguns rodando, vamos dar uma olhada agora no prometeus, só atualizar aqui, ele já viu que tem mais pods com aqueles atributos que eu sinalizei, com aquelas anotações que eu sinalizei e aí começou a coletar as métricas desses pods também. Então, minha API já está ali com as

**[17:37]** métricas sendo coletadas pelo Prometheus. Lá com o Docker, eu utilizei um exporter para coletar as métricas do MongoDB eu vou fazer isso aqui também utilizando o mesmo exporter que eu utilizei lá no compose só que aqui tem um detalhe importante se eu criar um outro deployment para coletar as métricas do meu MongoDB, se eu criar um outro deployment com pod, utilizando o exporter para coletar das instâncias lá do MongoDB, no caso aqui vai ser uma só, mas poderiam ser mais de uma, eu posso ter problemas. O exporter tem que ficar intimamente ligado ao container do MongoDB porque ele vai ter um exporter para cada um container com o exporter coletando de um container do MongoDB então para isso eu vou utilizar aqui aquele pattern que eu falei com vocês que é o sidecar onde eu tenho um pod onde eu tenho um container auxiliar para fazer algum requisito ali não funcional do container principal no caso aqui é o mongodb coleta de logs não cabe o mongodb cabe a esse container auxiliar. Então, vamos lá, deixa eu vir aqui, fechar aqui e botar name mongodb exporter image Fabrício Veronese barra no underscore exporter

**[19:48]** no caso vai ser o latest, vou botar aqui o resource vazio também para ele lembrando que não é uma boa prática mas aqui é só demonstração declarar que o port vai ser o 9216 e aqui o env eu vou colocar aqui uma colinha que eu tenho para não fazer cagada, colar aqui, beleza, então eu estou usando aqui o mesmo usuário, a mesma senha e aqui diferente lá do do eu tô buscando local host porque esses dois containers são no mesmo pod então eles compartilham ali o mesmo endereço de rede que eles estão entre aspas novamente numa mesma máquina virtual vamos dizer assim dentro do kubernetes ou numa mesma instância então eu utilizo o localhost beleza montei aqui o meu deploy já com a coleta de métricas vou aplicar esse cara caso eu utilizar o mongodb deployment e foi marco de ctl get pods e vai criar um outro container aqui ó que legal e já

**[21:33]** mostra aqui nesse caso aqui eu tenho dois containers nenhum ainda tá pronto não dá mais um tempinho agora os dois estão rodando os dois estão prontos e a gente confere lá no prometeus vamos ver aqui vamos dar uma olhada aqui 1 2 3 4 ah o que faltou aqui justamente declarar que esse cara vai ser coletado deixa eu pegar aqui as anotações vou adicionar aqui a porta que vai ser a 9216, matrix true, certo, vou aplicar de novo, get pods e tá aí mudando de novo para mim, no caso já até tá rodando, pô não prometeu de novo, atualiza esse cara, vamos dar uma olhada, aqui ó pods e já encontrou aqui mais um e ele inclusive bota as labels pra mim aqui ó, aplicação MongoDB, job Kubernetes pods, Kubernetes pod name que é o nome do pod, a instância, quena do pódio do coxa kubernetes aqui bota a pi já está começando aqui as métricas ou atualizar de novo seja tá

**[23:15]** pegando ainda não mora um pouquinho agora está pegando, está aqui pegando o MongoDB, se eu vier aqui em gráfico, inclusive consigo ver aqui o MongoDB underscore up, ele me mostra aqui que o MongoDB está em pé, está rodando. Então a gente já tem aqui o Prometheus rodando também no Kubernetes, tanto a aplicação quanto o Prometheus e vamos ver agora como é que funciona a parte de consulta com o PROMQL.

---

← [Instalação no Docker](../m02-instalacao/dp09-m02-a01-instalacao-no-docker.md) · [PromQL](../m03-consultando-as-metricas/dp09-m03-a01-promql.md) →
