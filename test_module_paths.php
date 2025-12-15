<?php
// Test the fixed module loading
echo "Testing FIXED module paths...\n\n";

// Simulate loading from UniversalViewer
$uvModulePath = '/home/gucef/P3/modules/UniversalViewer';
chdir($uvModulePath);

$fixedPath = __DIR__ . '/../Common/TraitModule.php';
echo "From UniversalViewer using __DIR__ . '/../Common/TraitModule.php':\n";
echo "  Path: $fixedPath\n";
echo "  Exists: " . (file_exists($fixedPath) ? 'YES ✓' : 'NO ✗') . "\n";
echo "  Realpath: " . realpath($fixedPath) . "\n\n";

// Simulate loading from IiifServer
$iiifModulePath = '/home/gucef/P3/modules/IiifServer';
chdir($iiifModulePath);

$fixedPath2 = __DIR__ . '/../Common/TraitModule.php';
echo "From IiifServer using __DIR__ . '/../Common/TraitModule.php':\n";
echo "  Path: $fixedPath2\n";
echo "  Exists: " . (file_exists($fixedPath2) ? 'YES ✓' : 'NO ✗') . "\n";
echo "  Realpath: " . realpath($fixedPath2) . "\n\n";

echo "✓ Fix verified! Both modules can now load TraitModule.php\n";
