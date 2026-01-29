<?php
/**
 * PHP example for receiving documents
 * Plugin: Emjysoft Rental Management Plugin Connector
 *
 * Requires Emjysoft Rental Management version 22 or higher
 * https://www.emjysoft.com/logiciel-gestion-locative/
 */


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
