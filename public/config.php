<?php
// Set SCANLY_BASE_URL to override the canonical URL for a different installation.
// Keep the live Hostinger beta's QR URLs canonical even if HTTPS is terminated upstream.
$baseUrl = getenv('SCANLY_BASE_URL') ?: '';
if ($baseUrl === '' && ($_SERVER['HTTP_HOST'] ?? '') === 'honored-lightskyblue-starling-87.hostingersite.com') {
    $baseUrl = 'https://honored-lightskyblue-starling-87.hostingersite.com';
}
// Storage MUST stay outside the publicly served document root.
return [
 'base_url' => $baseUrl,
 'storage' => getenv('SCANLY_STORAGE') ?: dirname(__DIR__).'/scanly-private',
 'max_codes' => 200,
];
