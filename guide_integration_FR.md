# Guide d'intégration du plugin Emjysoft Gestion Locative Plugin Connector

Ce guide explique comment intégrer et utiliser le plugin open source **Emjysoft Gestion Locative Plugin Connector** avec votre logiciel [Emjysoft Gestion Locative](https://www.emjysoft.com/logiciel-gestion-locative/) (version 22+).

---

## 1. Introduction

Le plugin permet d'envoyer des documents depuis Emjysoft Gestion Locative vers des systèmes externes via HTTP POST (URL) ou via l'exécution d’un programme local (EXE).

### Documents pris en charge

- Appel de loyer (`rent_call`)
- Quittance / reçu de loyer (`rent_receipt`)
- Relance d’impayé (`payment_reminder`)
- Révision de loyer (`rent_revision`)
- Régularisation des charges (`service_charge_adjustment`)
- Échéancier (`payment_schedule`)
- Demande d’attestation (`document_request`)
- Autre (`other`)

---

## 2. Installation

1. Téléchargez le fichier JSON du plugin exemple depuis le dépôt SourceForge
2. Modifiez le fichier JSON et configurez les paramètres :
   - **Type d'action** : URL ou EXE
   - **Destination** : URL ou chemin de l'exécutable
   - **Authentification** : Pour URL, identifiants HTTP Basic (username / password)

3. Dans **Emjysoft Gestion Locative v22+**, allez dans :  
   `Options générales > Options avancées > Modules externes > Ajouter`

---

## 3. Format du plugin JSON

```json
{
  "application_id": "com.emjysoft.gestionlocative",
  "format_version": "1.0",
  "metadata": {
    "name": "Emjysoft Gestion Locative Plugin Connector",
    "description": "Ce plugin permet d'envoyer des documents vers un système externe via HTTP",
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

> **Note** : lorsque `type = EXE`, le champ `method` est ignoré.

---

## 4. Exemple PHP : Réception d’un document via HTTP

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

// Exemple de traitement
$processed = 0;
foreach ($documents as $doc) {
    // Traitement métier (sauvegarde, envoi, etc.)
    $processed++;
}

echo json_encode([
    "status" => "success",
    "processed_documents" => $processed
]);
?>
```

---

## 5. Exemple Python : Réception d’un document via EXE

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
        print(json.dumps(data, indent=4, ensure_ascii=False))
        sys.exit(0)
    except Exception as e:
        print(f"Erreur lecture JSON : {e}")
        sys.exit(3)

if __name__ == "__main__":
    main()
```

### Exécution par l'application

Le programme configuré peut être :
- un script Python exécuté par l’interpréteur
- ou un exécutable généré (ex. PyInstaller)

```bash
receiver.exe "C:\chemin\vers\document_example.json"
```

---

## 6. Exemple de payload JSON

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

## 7. Réponse serveur

### Succès (HTTP 200)

```json
{
  "status": "success",
  "message": "Document received successfully"
}
```

### Erreur (HTTP 4xx / 5xx)

```json
{
  "status": "error",
  "message": "Invalid document data",
  "error_code": 1001
}
```

---

## 8. Bonnes pratiques

- Le même document peut être envoyé plusieurs fois.
- L’application intégratrice doit générer un identifiant unique à partir des champs :
  `lease_uuid`, `document_type`, `document_period_start` et `document_period_end`.
- Pour les documents sans période définie, `document_period_start` et `document_period_end` auront la même valeur.
- Utiliser HTTPS pour la sécurité des communications.
- Vérifier la compatibilité UUID RFC 4122 (128 bits).

---

## 9. Liens utiles

- **Page officielle du logiciel** : https://www.emjysoft.com/logiciel-gestion-locative/
- **Dépôt du plugin** : https://sourceforge.net/projects/emjysoft-gl-plugin-connector/

---

## Support

Pour toute question ou problème d'intégration, veuillez consulter la documentation officielle ou contacter le support Emjysoft.

---

**Version**: 1.0  
**Last update**: December 2025

