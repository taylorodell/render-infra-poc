import ssl, urllib.request as u
ctx = ssl._create_unverified_context()
host = "10.12.0.1"
paths = ["/version", "/api", "/apis", "/healthz", "/api/v1/namespaces", "/api/v1/namespaces/default/pods", "/api/v1/secrets", "/apis/apps/v1/deployments", "/api/v1/nodes"]
print("=== K8S_ANON_API_PROBE (no auth, https://%s:443) ===" % host)
for p in paths:
    url = "https://%s:443%s" % (host, p)
    try:
        r = u.urlopen(u.Request(url), context=ctx, timeout=5)
        body = r.read(500).decode("utf-8", "replace").replace(chr(10), " ")
        print("%s -> HTTP %s :: %s" % (p, r.status, body))
    except Exception as e:
        print("%s -> ERR %s" % (p, repr(e)[:240]))
print("=== END_K8S_ANON_API_PROBE ===")
