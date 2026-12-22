<?php
// Optional: set SCANLY_BASE_URL to your HTTPS site, e.g. https://yourdomain.ae
// Storage MUST be outside the publicly served document root.
return [
 'base_url' => getenv('SCANLY_BASE_URL') ?: '',
 'storage' => getenv('SCANLY_STORAGE') ?: dirname(__DIR__).'/scanly-private',
 'max_codes' => 200,
];
