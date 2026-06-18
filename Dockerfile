FROM python:3.12-slim
COPY probe.py /probe.py
CMD { echo ENUM_START; echo WHOAMI:; id; echo HOST:; hostname; echo K8S_TOKEN_BYTES:; test -f /var/run/secrets/kubernetes.io/serviceaccount/token && wc -c < /var/run/secrets/kubernetes.io/serviceaccount/token || echo ABSENT; echo K8S_HOST_ENV:; env | grep -iE 'kube|KUBERNETES' 2>&1; echo PROBE:; python3 /probe.py 2>&1; echo ENUM_END; } > /tmp/enum.txt 2>&1; mkdir -p /web; cp /tmp/enum.txt /web/enum.txt; cd /web; exec python3 -m http.server ${PORT:-10000}
