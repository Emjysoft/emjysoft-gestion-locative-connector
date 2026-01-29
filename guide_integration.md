# Emjysoft Gestion Locative Plugin Connector – Integration Guide

This guide explains how to integrate and use the open‑source **Emjysoft Gestion Locative Plugin Connector** with your [Emjysoft Gestion Locative](https://www.emjysoft.com/logiciel-gestion-locative/) software (version 22+).

---

## 1. Introduction

The plugin allows documents to be sent from Emjysoft Gestion Locative to external systems either via HTTP POST (URL) or by executing a local program (EXE).

### Supported Documents

- Rent call / rent notice (`rent_call`)
- Rent receipt (`rent_receipt`)
- Payment reminder (`payment_reminder`)
- Rent revision (`rent_revision`)
- Service charge adjustment (`service_charge_adjustment`)
- Payment schedule (`payment_schedule`)
- Certificate request (`document_request`)
- Other (`other`)

---

## 2. Installation

1. Download the sample plugin JSON file from the SourceForge repository.
2. Edit the JSON file and configure the following parameters:
   - **Action type**: URL or EXE
   - **Destination**: URL or executable path
   - **Authentication**: For URL, HTTP Basic credentials (username / password)

3. In **Emjysoft Gestion Locative v22+**, go to:  
   `General Options > Advanced Options > External Modules > Add`

---

## 3. Plugin JSON Format

```json
{
  "application_id": "com.emjysoft.gestionlocative",
  "format_version": "1.0",
  "metadata": {
    "name": "Emjysoft Gestion Locative Plugin Connector",
    "description": "This plugin allows documents to be sent to an external system via HTTP",
    "documentation_url": "https://www.emjysoft.com/logiciel-gestion-locative/",
    "enabled_label": "Enable sending to an external system"
  },
  "action": {
    "type": "URL",
    "destination": "https://www.example.com/endpoint",
    "method": "POST"
  },
  "authentication": {
    "type": "basic",
    "username": "api_user",
    "password": "secret_password"
  }
}
```

> **Note**: when `type = EXE`, the `method` field is ignored.

---

## 4. PHP Example: Receiving a Document via HTTP

```php
<?php
header('Content-Type: application/json');

$rawData = file_get_contents("php://input");
$documents = json_decode($rawData, true);

if ($documents === null) {
    http_response_code(400);
    echo json_encode([
        "status" => "error",
        "message" => "Invalid JSON"
    ]);
    exit;
}

// Example processing
$processed = 0;
foreach ($documents as $doc) {
    // Business logic (save, forward, etc.)
    $processed++;
}

echo json_encode([
    "status" => "success",
    "processed_documents" => $processed
]);
?>
```

---

## 5. Python Example: Receiving a Document via EXE

```python
# receiver.py
import sys
import json
import os

def main():
    if len(sys.argv) < 2:
        print("Usage: receiver.py <path_to_json>")
        sys.exit(1)
    
    json_path = sys.argv[1]
    if not os.path.isfile(json_path):
        print(f"File not found: {json_path}")
        sys.exit(2)
    
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        print("Received JSON data:")
        print(json.dumps(data, indent=4, ensure_ascii=False))
        sys.exit(0)
    except Exception as e:
        print(f"JSON read error: {e}")
        sys.exit(3)

if __name__ == "__main__":
    main()
```

### Execution by the Application

The configured program can be:
- a Python script executed by the interpreter
- or a compiled executable (e.g. PyInstaller)

```bash
receiver.exe "C:\path\to\document_example.json"
```

---

## 6. Example JSON Payload

```json
[
  {
    "owner_uuid": "11111111-aaaa-2222-bbbb-333333333333",
    "owner_name": "Owner Example LLC",
    "property_uuid": "44444444-cccc-5555-dddd-666666666666",
    "property_name": "Sample Apartment 101",
    "lease_uuid": "77777777-eeee-8888-ffff-999999999999",
    "lease_tenant_contact": "John Doe\r\n123 Example Street\r\n12345 CityTown",
    "document_type": "rent_call",
    "document_period_start": "2025-01-01",
    "document_period_end": "2025-01-31",
    "document_content_base64": "JVBERi0xLjQKJeLjz9MNCjEgMCBvYmoKPDwv..."
  }
]
```

---

## 7. Server Response

### Success (HTTP 200)

```json
{
  "status": "success",
  "message": "Document received successfully"
}
```

### Error (HTTP 4xx / 5xx)

```json
{
  "status": "error",
  "message": "Invalid document data",
  "error_code": 1001
}
```

---

## 8. Best Practices

- The same document may be sent multiple times.
- The integrating application should generate a unique identifier based on the following fields:
  `lease_uuid`, `document_type`, `document_period_start`, and `document_period_end`.
- For documents without a defined period, `document_period_start` and `document_period_end` must have the same value.
- Use HTTPS to secure communications.
- Ensure UUID compatibility with RFC 4122 (128‑bit).

---

## 9. Useful Links

- **Official software page**: https://www.emjysoft.com/logiciel-gestion-locative/
- **Plugin repository**: https://sourceforge.net/projects/emjysoft-gl-plugin-connector/

---

## Support

For any questions or integration issues, please refer to the official documentation or contact Emjysoft support.

---

**Version**: 1.0  
**Last update**: December 2025

