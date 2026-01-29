# Emjysoft Gestion Locative Plugin Connector

**Emjysoft Gestion Locative Plugin Connector** est un composant open source pour le logiciel [Emjysoft Gestion Locative](https://www.emjysoft.com/logiciel-gestion-locative/) (version minimale 22). Il permet d'envoyer des documents tels que quittances, appels de loyers, régularisations ou attestations vers des systèmes externes via HTTP ou un exécutable local.

---

## Table des matières

- [Fonctionnalités](#fonctionnalités)
- [Prérequis](#prérequis)
- [Installation](#installation)
- [Exemples d'utilisation](#exemples-dutilisation)
- [Configuration](#configuration)
- [Format des données](#format-des-données)
- [Documentation complète](#documentation-complète)
- [Licence](#licence)
- [Support](#support)

---

## Fonctionnalités

- Support des plugins JSON externes
- Transmission via HTTP POST ou EXE
- Authentification basique (username/password)
- UUID 128 bits pour baux, propriétaires et loctions
- Compatible avec Emjysoft Gestion Locative v22+
- Exemples PHP et Python inclus pour intégration rapide

### Documents pris en charge

- Appel de loyer (`rent_call`)
- Quittance / reçu de loyer (`rent_receipt`)
- Relance impayé (`payment_reminder`)
- Révision de loyer (`rent_revision`)
- Régularisation des charges (`service_charge_adjustment`)
- Échéancier (`payment_schedule`)
- Demande attestation (`document_request`)
- Autre (`other`)

---

## Prérequis

- **Emjysoft Gestion Locative** version 22 ou supérieure
- Pour l'intégration HTTP : serveur web avec PHP 8.x+ ou Python 3.x+
- Pour l'intégration EXE : Windows avec Python 3.x+ ou exécutable compilé

---

## Installation

1. Téléchargez le plugin JSON depuis ce dépôt
2. Dans le logiciel **Emjysoft Gestion Locative v22+**, naviguez vers :  
   `Options générales > Options avancées > Modules externes > Ajouter`
3. Sélectionnez le fichier JSON du plugin
4. Configurez les paramètres :
   - Type d'action (URL ou EXE)
   - Destination (URL endpoint ou chemin de l'exécutable)
   - Informations d'authentification (si nécessaire)

---

## Exemples d'utilisation

### Exemple PHP : Reception des documents via HTTP

```php
<?php
// Set header to return JSON
header('Content-Type: application/json');

// Read the request body
$rawData = file_get_contents("php://input");

// Decode JSON into an array
$documents = json_decode($rawData, true);

// Check if JSON is valid
if ($documents === null) {
    http_response_code(400);
    echo json_encode([
        "status" => "error",
        "message" => "Invalid JSON"
    ]);
    exit;
}

// For this example, just loop through documents and print info
foreach ($documents as $doc) {
    // Print some info for demonstration
    // In a real script, you might save the document or process it
    echo "Received document for property: " . ($doc['property_name'] ?? 'Unknown') . "\n";
}

// Return a success response
echo json_encode([
    "status" => "success",
    "message" => "Documents received successfully"
]);
?>
```


### Exemple Python : Recevoir des documents via EXE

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
        print("Données JSON reçues :")
        print(json.dumps(data, indent=4))
        sys.exit(0)
    except Exception as e:
        print(f"Erreur lecture JSON: {e}")
        sys.exit(3)

if __name__ == "__main__":
    main()
```

**Exécution par l'application :**

```bash
receiver.exe "C:\chemin\vers\document_example.json"
```

---

## Configuration

### Fichier JSON de plugin

```json
{
  "application_id": "com.emjysoft.gestionlocative",
  "format_version": "1.0",
  "metadata": {
    "name": "Emjysoft Gestion Locative Plugin Connector",
    "description": "Ce plugin permet d'envoyer des documents vers un système externe via HTTP ou EXE.",
    "documentation_url": "https://www.emjysoft.com/logiciel-gestion-locative/",
    "enabled_label": "Activer l'envoi vers un système externe"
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

---

## Format des données

### Exemple de payload JSON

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

### Réponse serveur attendue

**Succès (HTTP 200) :**

```json
{
  "status": "success",
  "message": "Document received successfully"
}
```

**Erreur (HTTP 4xx / 5xx) :**

```json
{
  "status": "error",
  "message": "Invalid document UUID",
  "error_code": 1001
}
```

---

## Documentation complète

Pour une documentation détaillée sur l'intégration et l'utilisation du plugin, consultez le [Guide d'intégration complet](guide_integration.md).

---

## Licence

Ce projet est sous licence MIT. Voir le fichier [LICENSE](LICENSE) pour plus de détails.

```
MIT License

Copyright (c) 2025 Emjysoft

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## Support

- **Site officiel** : [Emjysoft Gestion Locative](https://www.emjysoft.com/logiciel-gestion-locative/)
- **Dépôt SourceForge** : [Plugin Repository](https://sourceforge.net/)
- **Issues** : Signalez les bugs ou demandez des fonctionnalités via l'onglet "Issues" du dépôt

---

**Version** : 1.0  
**Dernière mise à jour** : Décembre 2025