
import json
from pathlib import Path

DS = {"type": "loki", "uid": "loki"}

LOGIN = r'{service="keycloak"} |= "type=\"LOGIN\""'
FAILED = r'{service="keycloak"} |= "type=\"LOGIN_ERROR\""'

ALLOWED = (
    '{service="pomerium"} | json '
    '| message="authorize check" '
    '| allow="true" | deny="false" '
    '| host=~"(crm|finance|rh|grafana)[.]securefinance[.]test"'
)

DENIED = (
    '{service="pomerium"} | json '
    '| message="http-request" | response_code="403"'
)

def count(query, period="$__range"):
    return f"sum(count_over_time({query} [{period}])) or vector(0)"

def target(expr, ref="A", legend="", instant=True):
    return {
        "refId": ref,
        "datasource": DS,
        "editorMode": "code",
        "expr": expr,
        "queryType": "instant" if instant else "range",
        "legendFormat": legend
    }

def panel(pid, title, kind, x, y, w, h, targets):
    return {
        "id": pid,
        "title": title,
        "type": kind,
        "datasource": DS,
        "gridPos": {"x": x, "y": y, "w": w, "h": h},
        "targets": targets
    }

panels = []

# Four security indicators
indicators = [
    ("Successful logins", LOGIN, "green"),
    ("Failed logins", FAILED, "red"),
    ("Allowed requests", ALLOWED, "green"),
    ("HTTP 403 responses", DENIED, "red")
]

for i, (title, query, color) in enumerate(indicators):
    p = panel(
        i + 1, title, "stat",
        i * 6, 0, 6, 5,
        [target(count(query))]
    )
    p["fieldConfig"] = {
        "defaults": {
            "decimals": 0,
            "color": {
                "mode": "fixed",
                "fixedColor": color
            }
        },
        "overrides": []
    }
    p["options"] = {
        "colorMode": "value",
        "graphMode": "none",
        "textMode": "value",
        "reduceOptions": {
            "calcs": ["lastNotNull"],
            "fields": "",
            "values": False
        }
    }
    panels.append(p)

# Authentication activity
panels.append(panel(
    5, "Authentication activity", "timeseries",
    0, 5, 24, 8,
    [
        target(count(LOGIN, "5m"), "A", "Successful", False),
        target(count(FAILED, "5m"), "B", "Failed", False)
    ]
))

# Allowed requests by application
panels.append(panel(
    6, "Allowed requests by application", "bargauge",
    0, 13, 12, 8,
    [target(
        f"sum by (host) (count_over_time({ALLOWED} [$__range]))",
        "A", "{{host}}"
    )]
))

# Authentication event distribution
p = panel(
    7, "Authentication events", "piechart",
    12, 13, 12, 8,
    [
        target(count(LOGIN), "A", "Successful"),
        target(count(FAILED), "B", "Failed")
    ]
)
p["options"] = {
    "pieType": "donut",
    "displayLabels": ["name", "percent"],
    "reduceOptions": {
        "calcs": ["lastNotNull"],
        "values": False
    }
}
panels.append(p)

# Recent security logs
panels.append(panel(
    8, "Recent security events", "logs",
    0, 21, 24, 12,
    [
        target(LOGIN, "A", "", False),
        target(FAILED, "B", "", False),
        target(DENIED, "C", "", False)
    ]
))

dashboard = {
    "id": None,
    "uid": "securefinance-security-v1",
    "title": "SecureFinance - Security Dashboard",
    "description": "Zero Trust security monitoring",
    "tags": ["ZTNA", "Security", "SecureFinance"],
    "timezone": "browser",
    "schemaVersion": 39,
    "version": 1,
    "editable": True,
    "refresh": "30s",
    "time": {"from": "now-6h", "to": "now"},
    "panels": panels
}

output = Path(
    "monitoring/grafana/dashboards/"
    "securefinance-security.json"
)

output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(json.dumps(dashboard, indent=2))

print(f"Dashboard generated: {output}")
print(f"Number of panels: {len(panels)}")
