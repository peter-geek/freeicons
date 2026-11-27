<?php
const SITE_NAME = 'freeicons';
const SITE_TAGLINE = 'Free SVG and PNG icons in ten styles, a gift to developers and designers';
const SITE_AUTHOR = '';
const SITE_AUTHOR_URL = '';
const SITE_LICENSE_NAME = 'Free for personal and commercial use under CC BY 4.0';
const SITE_LICENSE_URL = 'https://creativecommons.org/licenses/by/4.0/';
define('SITE_URL', (string)(getenv('FREEICONS_SITE_URL') ?: ''));
define('GOOGLE_VERIFICATION', (string)(getenv('FREEICONS_GOOGLE_VERIFICATION') ?: ''));
define('BING_VERIFICATION', (string)(getenv('FREEICONS_BING_VERIFICATION') ?: ''));
define('INDEXNOW_KEY', preg_match('/^[A-Za-z0-9-]{8,128}$/', (string)getenv('FREEICONS_INDEXNOW_KEY')) ? (string)getenv('FREEICONS_INDEXNOW_KEY') : '');
const DEFAULT_STYLE = 'regular';
const PACKAGE_NAME = 'freeicons-react';
const GIFT_NOTE = 'freeicons is an AI-generated icon library, hosted by an individual as a way of giving back to the developer community and to designers.';
const GIFT_QUOTE = "It's a gift... please take it.";
const DONATE_WHATSAPP = '+256703396923';
const DONATE_EMAIL = 'coderscave1@gmail.com';
define('STORE_DIR', rtrim((string)(getenv('FREEICONS_STORE_DIR') ?: dirname(__DIR__, 2) . '/storage'), '/'));
define('GEO_DIR', rtrim((string)(getenv('FREEICONS_GEO_DIR') ?: dirname(__DIR__, 2) . '/storage/geo'), '/'));
