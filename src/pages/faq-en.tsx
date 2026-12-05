import { html } from 'hono/html'

export const faqPageEn = () => html`
<!DOCTYPE html>
<html data-tw-theme="default" lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" data-site-csp="1" content="default-src 'self'; base-uri 'self'; object-src 'none'; script-src 'self' 'sha256-paNMJQ98Ske2i705zEJyjJZr0QpsN8allbraLcY1Py8='; script-src-attr 'unsafe-hashes' 'sha256-H9HYv2JJ33/zeu9NKvA8DArlSqEd3+LHMfY0E5hZHXk='; style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://fonts.googleapis.com; img-src 'self' data: blob: https://fonts.googleapis.com; font-src 'self' data: https://cdn.jsdelivr.net https://fonts.gstatic.com; connect-src 'self'; frame-src 'self' blob:; media-src 'self' data: blob:; worker-src 'self' blob:; form-action 'self'">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>FAQ - VeritasChain Certified (VC-Certified)</title>

    <link href="https://cdn.jsdelivr.net/npm/@fortawesome/fontawesome-free@6.4.0/css/all.min.css" rel="stylesheet">
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        
        body {
            font-family: 'Inter', sans-serif;
        }
        
        .faq-item {
            transition: all 0.3s ease;
        }
        
        .faq-item:hover {
            background-color: #f9fafb;
        }
        
        .faq-answer {
            max-height: 0;
            overflow: hidden;
            transition: max-height 0.4s ease-out, opacity 0.3s ease-out;
            opacity: 0;
        }
        
        .faq-answer.active {
            max-height: 1000px;
            opacity: 1;
            transition: max-height 0.5s ease-in, opacity 0.4s ease-in;
        }
        
        .faq-icon {
            transition: transform 0.3s ease;
        }
        
        .faq-icon.rotate {
            transform: rotate(180deg);
        }
        
        .category-badge {
            display: inline-block;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 600;
            text-transform: uppercase;
        }
        
        .badge-scope { background: #FEF3C7; color: #92400E; }
        .badge-privacy { background: #DBEAFE; color: #1E40AF; }
        .badge-tier { background: #DCFCE7; color: #166534; }
        .badge-governance { background: #F3E8FF; color: #6B21A8; }
        .badge-process { background: #FEE2E2; color: #991B1B; }
        
        .highlight {
            background: linear-gradient(180deg, transparent 65%, #FDE047 65%);
            font-weight: 600;
        }
        
        .warning-box {
            border-left: 4px solid #F59E0B;
            background: #FFFBEB;
        }
        
        .info-box {
            border-left: 4px solid #3B82F6;
            background: #EFF6FF;
        }
        
        .lang-switcher {
            position: fixed;
            top: 20px;
            right: 20px;
            z-index: 1000;
        }

        .lang-dropdown {
            position: relative;
            display: inline-block;
        }

        .lang-dropdown-content {
            display: none;
            position: absolute;
            right: 0;
            top: 100%;
            background-color: white;
            min-width: 120px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
            border-radius: 0.5rem;
            overflow: hidden;
            margin-top: 4px;
        }

        .lang-dropdown:hover .lang-dropdown-content {
            display: block;
        }

        .lang-dropdown-content a {
            color: #374151;
            padding: 10px 16px;
            text-decoration: none;
            display: block;
            font-size: 0.875rem;
        }

        .lang-dropdown-content a:hover {
            background-color: #f3f4f6;
        }
    </style>
    <link rel="stylesheet" href="/assets/css/interior.css">
    <link rel="stylesheet" href="/assets/css/site-tailwind.css">
</head>
<body class="bg-gradient-to-br from-slate-50 to-slate-100 min-h-screen">
    <!-- Language Switcher -->
    <div class="lang-switcher">
        <div class="lang-dropdown">
            <button class="bg-white hover:bg-gray-50 px-4 py-2 rounded-lg shadow-md text-sm font-semibold text-gray-700 transition-colors flex items-center gap-2">
                <i class="fas fa-language"></i>
                English
                <i class="fas fa-chevron-down text-xs"></i>
            </button>
            <div class="lang-dropdown-content">
                <a href="/ja"><i class="fas fa-globe mr-2"></i>日本語</a>
                <a href="/zh"><i class="fas fa-globe mr-2"></i>中文</a>
            </div>
        </div>
    </div>

    <!-- Header -->
    <header class="bg-gradient-to-r from-slate-900 to-slate-800 text-white py-8 shadow-xl">
        <div class="max-w-5xl mx-auto px-6">
            <div class="flex items-center gap-4 mb-4">
                <i class="fas fa-shield-alt text-4xl text-blue-400"></i>
                <div>
                    <h1 class="text-3xl font-bold tracking-tight">VeritasChain Certified (VC-Certified)</h1>
                    <p class="text-slate-300 text-sm mt-1">Frequently Asked Questions (FAQ)</p>
                </div>
            </div>
            <p class="text-slate-200 text-lg italic border-l-4 border-blue-400 pl-4">
                Encoding Trust in the Algorithmic Age
            </p>
        </div>
    </header>

    <!-- Introduction -->
    <div class="max-w-5xl mx-auto px-6 py-8">
        <div class="bg-white rounded-lg shadow-md p-6 mb-8">
            <p class="text-gray-700 leading-relaxed">
                This FAQ section addresses key technical, legal, and ethical questions about the 
                <strong class="highlight">VC-Certified</strong> certification program operated by 
                <strong>VeritasChain Standards Organization (VSO)</strong>.
            </p>
            <div class="mt-4 info-box p-4 rounded-md">
                <p class="text-sm text-gray-700">
                    <i class="fas fa-info-circle text-blue-500 mr-2"></i>
                    <strong>Purpose:</strong> To proactively address common questions and enhance trust by clarifying what VC-Certified does—and doesn't—guarantee.
                </p>
            </div>
        </div>

        <!-- Category 1: Scope & Limitations -->
        <div class="mb-6">
            <h2 class="text-2xl font-bold text-gray-800 mb-4 flex items-center gap-3">
                <span class="category-badge badge-scope">
                    <i class="fas fa-chart-line mr-1"></i>Scope
                </span>
                <span>1. Certification Scope & Limitations</span>
            </h2>
            
            <!-- FAQ Item 1 -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-university text-yellow-600 mr-2"></i>
                            Q. Does VC-Certified guarantee a company's financial stability or solvency?
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="warning-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-amber-900">
                            <i class="fas fa-exclamation-triangle mr-2"></i>
                            A. No, this certification does NOT guarantee financial health or solvency.
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            <strong class="highlight">VC-Certified</strong> certifies only that a system 
                            <strong class="text-blue-600">technically complies</strong> with the 
                            <strong>VeritasChain Protocol (VCP)</strong> international standard.
                        </p>
                        <p class="font-semibold text-gray-800">Specifically, we verify that the following are mathematically and cryptographically correct:</p>
                        <ul class="list-disc list-inside space-y-2 ml-4">
                            <li><i class="fas fa-check-circle text-green-500 mr-2"></i>Trading data is <strong>tamper-evident</strong> (append-only)</li>
                            <li><i class="fas fa-check-circle text-green-500 mr-2"></i>Algorithm <strong>decision-making processes</strong> are recorded</li>
                            <li><i class="fas fa-check-circle text-green-500 mr-2"></i>Time synchronization and numerical precision meet specified <strong>Tier requirements</strong></li>
                        </ul>
                        <div class="warning-box p-4 rounded-md mt-4">
                            <p class="text-sm text-gray-800">
                                <strong><i class="fas fa-ban text-red-500 mr-2"></i>Important:</strong> 
                                VSO does <strong>NOT guarantee or endorse</strong> any company's:
                            </p>
                            <ul class="text-sm text-gray-700 mt-2 space-y-1 ml-4">
                                <li>• Solvency or ability to meet financial obligations</li>
                                <li>• Business continuity or long-term viability</li>
                                <li>• Investment product profitability or returns</li>
                            </ul>
                        </div>
                    </div>
                </div>
            </div>

            <!-- FAQ Item 2 -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-handshake text-purple-600 mr-2"></i>
                            Q. Does VSO endorse specific investment strategies or brokers?
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="warning-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-amber-900">
                            <i class="fas fa-times-circle mr-2"></i>
                            A. No, VSO maintains a strict "Non-Endorsement Policy."
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            <strong>VSO is a neutral international standards organization.</strong>
                            Issuing a certification badge indicates only that a system 
                            <strong class="highlight">meets transparency standards</strong>—it is NOT an endorsement 
                            of that company's products or services.
                        </p>
                        <p>
                            VSO maintains a <strong class="text-blue-600">vendor-neutral</strong> stance and aims to improve the health of the entire market ecosystem.
                        </p>
                    </div>
                </div>
            </div>
        </div>

        <!-- Category 2: Data & Privacy -->
        <div class="mb-6">
            <h2 class="text-2xl font-bold text-gray-800 mb-4 flex items-center gap-3">
                <span class="category-badge badge-privacy">
                    <i class="fas fa-lock mr-1"></i>Privacy
                </span>
                <span>2. Data Privacy & Security</span>
            </h2>
            
            <!-- FAQ Item 3 -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-user-shield text-blue-600 mr-2"></i>
                            Q. Can certification lead to customer personal information being exposed to VSO or third parties?
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-shield-alt mr-2"></i>
                            A. No, personal information is protected by the VCP-PRIVACY module.
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            VCP's design philosophy balances <strong class="highlight">"public truth (Veritas)"</strong> with 
                            <strong class="highlight">"privacy protection."</strong>
                        </p>
                        <div class="grid md:grid-cols-2 gap-4 mt-4">
                            <div class="border-l-4 border-blue-500 bg-blue-50 p-4 rounded">
                                <h4 class="font-bold text-blue-900 mb-2">
                                    <i class="fas fa-hashtag mr-2"></i>Hashing
                                </h4>
                                <p class="text-sm text-gray-700">
                                    What's recorded on blockchain or audit logs are <strong>hash values (fingerprints)</strong> 
                                    of data—not the original personal information.
                                </p>
                            </div>
                            <div class="border-l-4 border-purple-500 bg-purple-50 p-4 rounded">
                                <h4 class="font-bold text-purple-900 mb-2">
                                    <i class="fas fa-trash-alt mr-2"></i>Crypto-shredding
                                </h4>
                                <p class="text-sm text-gray-700">
                                    Personal Identifiable Information (PII) is encrypted with unique per-user keys. 
                                    For <strong>GDPR's "Right to be Forgotten,"</strong> destroying the decryption key 
                                    makes the data <strong class="text-red-600">mathematically unrecoverable.</strong>
                                </p>
                            </div>
                        </div>
                        <p class="mt-4 font-semibold text-gray-800">
                            <i class="fas fa-check-double text-green-500 mr-2"></i>
                            Therefore, <strong>it is technically impossible for VSO or third parties to extract customer names or addresses</strong> from audit logs.
                        </p>
                    </div>
                </div>
            </div>

            <!-- FAQ Item 4 -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-cubes text-indigo-600 mr-2"></i>
                            Q. Can anyone view data recorded on the blockchain?
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-eye mr-2"></i>
                            A. Only "data necessary for verification" is made transparent.
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            In VCP-compliant systems, transaction <strong>hash values</strong> and 
                            <strong>Merkle Roots</strong> are anchored to public chains.
                        </p>
                        <p>
                            This allows users to verify <strong class="highlight">"whether my trades were tampered with"</strong> 
                            using Explorer tools.
                        </p>
                        <div class="warning-box p-4 rounded-md mt-4">
                            <p class="text-sm text-gray-800">
                                <strong><i class="fas fa-shield-alt text-amber-600 mr-2"></i>Protected Information:</strong>
                                The specific logic of algorithms (intellectual property) and detailed trading information of others are NOT exposed.
                            </p>
                        </div>
                        <p class="mt-4">
                            VCP provides <strong class="highlight text-blue-600">"verifiable transparency"</strong> that sits between 
                            <strong class="text-red-600">"black box (opaque)"</strong> and 
                            <strong class="text-green-600">"glass house (fully exposed)."</strong>
                        </p>
                    </div>
                </div>
            </div>
        </div>

        <!-- Category 3: Tiers & Value -->
        <div class="mb-6">
            <h2 class="text-2xl font-bold text-gray-800 mb-4 flex items-center gap-3">
                <span class="category-badge badge-tier">
                    <i class="fas fa-layer-group mr-1"></i>Tiers
                </span>
                <span>3. Certification Tiers & Technical Value</span>
            </h2>
            
            <!-- FAQ Item 5 -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-medal text-gray-400 mr-2"></i>
                            Q. Is Silver Tier (for retail/prop firms) meaningful if time sync is "Best-Effort"?
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-check-circle mr-2"></i>
                            A. Yes, it provides extremely strong "proof value."
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            While <strong>Silver Tier</strong> doesn't require atomic-clock precision (PTPv2), 
                            it makes <strong class="highlight">"retroactive fraud detectable."</strong>
                        </p>
                        <div class="grid gap-3 mt-4">
                            <div class="flex items-start gap-3 p-3 bg-green-50 border border-green-200 rounded">
                                <i class="fas fa-fingerprint text-green-600 text-xl mt-1"></i>
                                <div>
                                    <h4 class="font-bold text-green-900">UUID v7 Ordering</h4>
                                    <p class="text-sm text-gray-700">All events are assigned time-ordered IDs.</p>
                                </div>
                            </div>
                            <div class="flex items-start gap-3 p-3 bg-blue-50 border border-blue-200 rounded">
                                <i class="fas fa-chain-broken text-blue-600 text-xl mt-1"></i>
                                <div>
                                    <h4 class="font-bold text-blue-900">Retroactive Tampering Detection</h4>
                                    <p class="text-sm text-gray-700">Data is anchored to blockchain every 24 hours.</p>
                                </div>
                            </div>
                        </div>
                        <div class="warning-box p-4 rounded-md mt-4">
                            <p class="text-sm text-gray-800">
                                <strong><i class="fas fa-ban text-red-600 mr-2"></i>Fraud Types Made Detectable:</strong>
                            </p>
                            <ul class="text-sm text-gray-700 mt-2 space-y-1">
                                <li>• "Deleting unfavorable trades after the fact"</li>
                                <li>• "Inserting fake data with past timestamps"</li>
                            </ul>
                            <p class="text-sm text-gray-800 mt-2">
                                These typical frauds become <strong>detectable even when committed by database administrators.</strong>
                            </p>
                        </div>
                        <p class="mt-4 font-semibold text-green-700">
                            <i class="fas fa-star text-yellow-500 mr-2"></i>
                            Silver Tier is a powerful tool to resolve <strong>trust disputes ("he said, she said")</strong> while keeping costs low.
                        </p>
                    </div>
                </div>
            </div>

            <!-- FAQ Item 6 -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-plug text-green-600 mr-2"></i>
                            Q. Does implementation require replacing existing systems?
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-check-circle mr-2"></i>
                            A. No, "sidecar" deployment is possible.
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            VCP provides adapters (SDKs and bridges) that <strong class="highlight">run alongside</strong> existing 
                            <strong>FIX engines</strong> and trading servers (MT4/MT5, etc.) to generate audit logs 
                            <strong>without modifying</strong> the existing infrastructure.
                        </p>
                        <div class="bg-gradient-to-r from-green-50 to-emerald-50 border border-green-200 p-4 rounded-lg mt-4">
                            <p class="text-sm text-gray-800">
                                <strong><i class="fas fa-code text-green-600 mr-2"></i>For Retail Brokers & Prop Firms:</strong>
                            </p>
                            <p class="text-sm text-gray-700 mt-2">
                                The <code class="bg-white px-2 py-1 rounded border text-green-700">vcp-sidecar-guide</code> repository documents a sidecar integration for MT4/MT5 (with VCP v1.0 reference code), 
                                which minimizes impact on existing environments while enabling certification.
                            </p>
                        </div>
                    </div>
                </div>
            </div>

            <!-- FAQ Item: Prop Firms Silver Tier -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-briefcase text-amber-600 mr-2"></i>
                            Q. Can proprietary trading firms use Silver Tier for production?
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-check-circle mr-2"></i>
                            A. Yes. Silver Tier is designed for retail/prop environments where best-effort synchronization is acceptable.
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            <strong>Silver Tier</strong> provides all the core benefits of VCP compliance:
                        </p>
                        <ul class="list-disc list-inside space-y-1 ml-4">
                            <li>Cryptographically tamper-evident logs</li>
                            <li>UUID v7 time-ordered event logging</li>
                            <li>24-hour blockchain anchoring</li>
                            <li>Protection against retroactive data manipulation</li>
                        </ul>
                        <p class="mt-3">
                            For prop firms where <strong>millisecond-level timing</strong> is sufficient (not microsecond/nanosecond HFT), 
                            Silver Tier offers an excellent balance of <strong class="highlight">compliance value and implementation cost</strong>.
                        </p>
                    </div>
                </div>
            </div>

            <!-- FAQ Item: Exchanges Platinum Tier -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-exchange-alt text-indigo-600 mr-2"></i>
                            Q. Do exchanges require Platinum Tier?
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-info-circle mr-2"></i>
                            A. Not strictly required, but recommended for high-frequency trading environments.
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            <strong class="text-purple-700">Platinum Tier</strong> is recommended for environments requiring:
                        </p>
                        <div class="grid md:grid-cols-2 gap-3 mt-3">
                            <div class="flex items-start gap-2 p-3 bg-purple-50 border border-purple-200 rounded">
                                <i class="fas fa-clock text-purple-600 mt-1"></i>
                                <div>
                                    <strong class="text-purple-900">PTP v2 Synchronization</strong>
                                    <p class="text-sm text-gray-600">Microsecond/nanosecond precision</p>
                                </div>
                            </div>
                            <div class="flex items-start gap-2 p-3 bg-purple-50 border border-purple-200 rounded">
                                <i class="fas fa-bolt text-purple-600 mt-1"></i>
                                <div>
                                    <strong class="text-purple-900">SBE Encoding</strong>
                                    <p class="text-sm text-gray-600">Simple Binary Encoding for speed</p>
                                </div>
                            </div>
                            <div class="flex items-start gap-2 p-3 bg-purple-50 border border-purple-200 rounded">
                                <i class="fas fa-network-wired text-purple-600 mt-1"></i>
                                <div>
                                    <strong class="text-purple-900">FIX Engine Integration</strong>
                                    <p class="text-sm text-gray-600">Native protocol support</p>
                                </div>
                            </div>
                            <div class="flex items-start gap-2 p-3 bg-purple-50 border border-purple-200 rounded">
                                <i class="fas fa-key text-purple-600 mt-1"></i>
                                <div>
                                    <strong class="text-purple-900">HSM Key Management</strong>
                                    <p class="text-sm text-gray-600">Hardware security modules</p>
                                </div>
                            </div>
                        </div>
                        <p class="mt-3 text-sm text-gray-600">
                            Organizations can choose the tier that matches their operational requirements.
                        </p>
                    </div>
                </div>
            </div>
        </div>

        <!-- Category 4: Governance & Future -->
        <div class="mb-6">
            <h2 class="text-2xl font-bold text-gray-800 mb-4 flex items-center gap-3">
                <span class="category-badge badge-governance">
                    <i class="fas fa-balance-scale mr-1"></i>Governance
                </span>
                <span>4. Governance & Future-Proofing</span>
            </h2>
            
            <!-- FAQ Item 7 -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-atom text-purple-600 mr-2"></i>
                            Q. What happens when quantum computers arrive? Will security be compromised?
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-rocket mr-2"></i>
                            A. VCP is equipped with "Crypto Agility" and is already prepared.
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            Currently, we default to the fast <strong class="text-blue-600">Ed25519 signature</strong> algorithm, 
                            but the specification defines a migration path to 
                            <strong class="highlight">Post-Quantum Cryptography (PQC)</strong>.
                        </p>
                        <div class="bg-gradient-to-r from-purple-50 to-indigo-50 border border-purple-200 p-4 rounded-lg mt-4">
                            <h4 class="font-bold text-purple-900 mb-2">
                                <i class="fas fa-road mr-2"></i>Future Migration Path
                            </h4>
                            <p class="text-sm text-gray-700">
                                When quantum computing threats become real, we will 
                                <strong>seamlessly upgrade</strong> to NIST-standard algorithms like 
                                <strong class="text-purple-700">Dilithium</strong>, 
                                ensuring the authenticity of records for the future.
                            </p>
                        </div>
                    </div>
                </div>
            </div>

            <!-- FAQ Item 8 -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-gavel text-blue-600 mr-2"></i>
                            Q. Does VCP address the EU AI Act?
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-check-circle mr-2"></i>
                            A. Yes, support is built into the protocol.
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            The <strong class="text-blue-600">VCP-GOV</strong> extension module includes fields for storing:
                        </p>
                        <ul class="list-disc list-inside space-y-1 ml-4">
                            <li>AI algorithm decision factors</li>
                            <li>Risk classification</li>
                            <li>Human oversight records</li>
                        </ul>
                        <div class="bg-gradient-to-r from-blue-50 to-sky-50 border border-blue-200 p-4 rounded-lg mt-4">
                            <p class="text-sm text-gray-800">
                                <strong><i class="fas fa-shield-alt text-blue-600 mr-2"></i>Compliance Support:</strong>
                            </p>
                            <p class="text-sm text-gray-700 mt-2">
                                This produces evidence relevant to <strong>high-risk AI system</strong> requirements for 
                                <strong class="highlight">transparency and record-keeping.</strong>
                            </p>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Category 5: Certification Process & Compliance -->
        <div class="mb-6">
            <h2 class="text-2xl font-bold text-gray-800 mb-4 flex items-center gap-3">
                <span class="category-badge badge-process">
                    <i class="fas fa-clipboard-check mr-1"></i>Process
                </span>
                <span>5. Certification Process & Compliance</span>
            </h2>
            
            <!-- FAQ: Is certification mandatory? -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-question-circle text-red-600 mr-2"></i>
                            Q. Is VC-Certified mandatory for using VCP?
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-times-circle mr-2"></i>
                            A. No. VC-Certified is optional and is not required to implement the VeritasChain Protocol (VCP).
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            Organizations may deploy VCP freely under the <strong>open standard license</strong>, 
                            with or without certification.
                        </p>
                        <div class="bg-gradient-to-r from-blue-50 to-sky-50 border border-blue-200 p-4 rounded-lg mt-4">
                            <p class="text-sm text-gray-800">
                                <strong><i class="fas fa-unlock text-blue-600 mr-2"></i>Open Standard:</strong>
                            </p>
                            <p class="text-sm text-gray-700 mt-2">
                                VCP is designed as an <strong class="highlight">open international standard</strong>. 
                                Certification provides third-party verification but is not a prerequisite for implementation.
                            </p>
                        </div>
                    </div>
                </div>
            </div>

            <!-- FAQ: Does it replace audits? -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-file-contract text-orange-600 mr-2"></i>
                            Q. Does VC-Certified replace legal, financial, or regulatory audits?
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="warning-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-amber-900">
                            <i class="fas fa-exclamation-triangle mr-2"></i>
                            A. No. VC-Certified evaluates only technical compliance with VCP.
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            It does <strong class="text-red-600">NOT replace</strong>:
                        </p>
                        <ul class="list-disc list-inside space-y-1 ml-4">
                            <li>Statutory financial audits</li>
                            <li>Licensing requirements</li>
                            <li>Regulatory examinations</li>
                            <li>Legal compliance reviews</li>
                        </ul>
                        <div class="warning-box p-4 rounded-md mt-4">
                            <p class="text-sm text-gray-800">
                                <strong><i class="fas fa-info-circle text-amber-600 mr-2"></i>Important Distinction:</strong>
                            </p>
                            <p class="text-sm text-gray-700 mt-2">
                                VC-Certified is a <strong>technical compliance certification</strong>, not a regulatory license or financial audit. 
                                Organizations should maintain all required regulatory and financial compliance independently.
                            </p>
                        </div>
                    </div>
                </div>
            </div>

            <!-- FAQ: How long does certification take? -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-calendar-alt text-teal-600 mr-2"></i>
                            Q. How long does certification take?
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-clock mr-2"></i>
                            A. The certification process is designed to be completed within 2–6 weeks.
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            The timeline depends on several factors:
                        </p>
                        <div class="grid md:grid-cols-3 gap-3 mt-3">
                            <div class="flex flex-col items-center p-4 bg-teal-50 border border-teal-200 rounded-lg text-center">
                                <i class="fas fa-layer-group text-teal-600 text-2xl mb-2"></i>
                                <strong class="text-teal-900">Integration Depth</strong>
                                <p class="text-xs text-gray-600 mt-1">Complexity of system integration</p>
                            </div>
                            <div class="flex flex-col items-center p-4 bg-teal-50 border border-teal-200 rounded-lg text-center">
                                <i class="fas fa-database text-teal-600 text-2xl mb-2"></i>
                                <strong class="text-teal-900">Log Volume</strong>
                                <p class="text-xs text-gray-600 mt-1">Amount of data to verify</p>
                            </div>
                            <div class="flex flex-col items-center p-4 bg-teal-50 border border-teal-200 rounded-lg text-center">
                                <i class="fas fa-tools text-teal-600 text-2xl mb-2"></i>
                                <strong class="text-teal-900">Technical Readiness</strong>
                                <p class="text-xs text-gray-600 mt-1">Existing VCP implementation</p>
                            </div>
                        </div>
                        <p class="mt-4 text-sm text-gray-600">
                            Organizations with pre-existing VCP implementations typically complete certification faster.
                        </p>
                    </div>
                </div>
            </div>

            <!-- FAQ: What does certification NOT cover? -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-ban text-red-600 mr-2"></i>
                            Q. What does the certification NOT cover?
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="warning-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-amber-900">
                            <i class="fas fa-exclamation-circle mr-2"></i>
                            A. VC-Certified focuses exclusively on technical VCP compliance.
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            <strong class="text-red-600">VC-Certified does NOT evaluate:</strong>
                        </p>
                        <div class="grid md:grid-cols-2 gap-3 mt-3">
                            <div class="flex items-center gap-2 p-3 bg-red-50 border border-red-200 rounded">
                                <i class="fas fa-times-circle text-red-500"></i>
                                <span>Financial soundness</span>
                            </div>
                            <div class="flex items-center gap-2 p-3 bg-red-50 border border-red-200 rounded">
                                <i class="fas fa-times-circle text-red-500"></i>
                                <span>Trading strategy quality</span>
                            </div>
                            <div class="flex items-center gap-2 p-3 bg-red-50 border border-red-200 rounded">
                                <i class="fas fa-times-circle text-red-500"></i>
                                <span>Profitability or returns</span>
                            </div>
                            <div class="flex items-center gap-2 p-3 bg-red-50 border border-red-200 rounded">
                                <i class="fas fa-times-circle text-red-500"></i>
                                <span>Risk appetite appropriateness</span>
                            </div>
                            <div class="flex items-center gap-2 p-3 bg-red-50 border border-red-200 rounded">
                                <i class="fas fa-times-circle text-red-500"></i>
                                <span>Business performance</span>
                            </div>
                            <div class="flex items-center gap-2 p-3 bg-red-50 border border-red-200 rounded">
                                <i class="fas fa-times-circle text-red-500"></i>
                                <span>AML/KYC compliance</span>
                            </div>
                            <div class="flex items-center gap-2 p-3 bg-red-50 border border-red-200 rounded md:col-span-2">
                                <i class="fas fa-times-circle text-red-500"></i>
                                <span>Customer funds handling or custody practices</span>
                            </div>
                        </div>
                        <div class="info-box p-4 rounded-md mt-4">
                            <p class="text-sm text-gray-800">
                                <strong><i class="fas fa-check-circle text-blue-600 mr-2"></i>What it DOES cover:</strong>
                                Technical compliance with VCP specifications—ensuring data integrity, cryptographic correctness, and audit trail immutability.
                            </p>
                        </div>
                    </div>
                </div>
            </div>

            <!-- FAQ: Can certification be revoked? -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-user-slash text-red-700 mr-2"></i>
                            Q. Can VSO revoke a VC-Certified status?
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="warning-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-amber-900">
                            <i class="fas fa-gavel mr-2"></i>
                            A. Yes. Certification may be revoked under specific conditions.
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            <strong>Grounds for revocation include:</strong>
                        </p>
                        <div class="space-y-2 mt-3">
                            <div class="flex items-start gap-3 p-3 bg-red-50 border-l-4 border-red-500 rounded-r">
                                <i class="fas fa-edit text-red-600 mt-1"></i>
                                <div>
                                    <strong class="text-red-900">Log Manipulation</strong>
                                    <p class="text-sm text-gray-600">Tampering with or falsifying audit logs</p>
                                </div>
                            </div>
                            <div class="flex items-start gap-3 p-3 bg-red-50 border-l-4 border-red-500 rounded-r">
                                <i class="fas fa-trash-alt text-red-600 mt-1"></i>
                                <div>
                                    <strong class="text-red-900">Module Removal</strong>
                                    <p class="text-sm text-gray-600">Removing VCP-required modules after certification</p>
                                </div>
                            </div>
                            <div class="flex items-start gap-3 p-3 bg-red-50 border-l-4 border-red-500 rounded-r">
                                <i class="fas fa-robot text-red-600 mt-1"></i>
                                <div>
                                    <strong class="text-red-900">AI Metadata Falsification</strong>
                                    <p class="text-sm text-gray-600">Falsifying AI governance metadata (VCP-GOV)</p>
                                </div>
                            </div>
                            <div class="flex items-start gap-3 p-3 bg-red-50 border-l-4 border-red-500 rounded-r">
                                <i class="fas fa-unlink text-red-600 mt-1"></i>
                                <div>
                                    <strong class="text-red-900">Verification Failure</strong>
                                    <p class="text-sm text-gray-600">Audit proofs that fail cryptographic verification</p>
                                </div>
                            </div>
                            <div class="flex items-start gap-3 p-3 bg-red-50 border-l-4 border-red-500 rounded-r">
                                <i class="fas fa-exclamation-triangle text-red-600 mt-1"></i>
                                <div>
                                    <strong class="text-red-900">Policy Violations</strong>
                                    <p class="text-sm text-gray-600">Material violations of VSO non-endorsement policy</p>
                                </div>
                            </div>
                        </div>
                        <div class="bg-gradient-to-r from-slate-100 to-slate-200 p-4 rounded-lg mt-4">
                            <p class="text-sm text-gray-800">
                                <strong><i class="fas fa-shield-alt text-slate-600 mr-2"></i>Integrity Assurance:</strong>
                            </p>
                            <p class="text-sm text-gray-700 mt-2">
                                This revocation policy ensures that <strong class="highlight">VC-Certified maintains its integrity</strong> 
                                as a mark of genuine technical compliance. Organizations must continuously uphold VCP standards.
                            </p>
                        </div>
                    </div>
                </div>
            </div>

            <!-- FAQ: International Recognition -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-globe text-blue-600 mr-2"></i>
                            Q. Will certification be recognized internationally?
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-handshake mr-2"></i>
                            A. VC-Certified currently has no formal international recognition. VSO seeks engagement with regulatory, academic, and technical communities to promote interoperability.
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            <strong class="highlight">VC-Certified is not a regulatory license</strong> but may support compliance documentation 
                            for various jurisdictions.
                        </p>
                        <div class="grid md:grid-cols-3 gap-3 mt-4">
                            <div class="flex flex-col items-center p-4 bg-blue-50 border border-blue-200 rounded-lg text-center">
                                <i class="fas fa-university text-blue-600 text-2xl mb-2"></i>
                                <strong class="text-blue-900 text-sm">Regulatory Bodies</strong>
                                <p class="text-xs text-gray-600 mt-1">Engagement with financial regulators</p>
                            </div>
                            <div class="flex flex-col items-center p-4 bg-blue-50 border border-blue-200 rounded-lg text-center">
                                <i class="fas fa-graduation-cap text-blue-600 text-2xl mb-2"></i>
                                <strong class="text-blue-900 text-sm">Academic Partners</strong>
                                <p class="text-xs text-gray-600 mt-1">Research collaboration</p>
                            </div>
                            <div class="flex flex-col items-center p-4 bg-blue-50 border border-blue-200 rounded-lg text-center">
                                <i class="fas fa-cogs text-blue-600 text-2xl mb-2"></i>
                                <strong class="text-blue-900 text-sm">Technical Standards</strong>
                                <p class="text-xs text-gray-600 mt-1">Industry interoperability</p>
                            </div>
                        </div>
                        <p class="mt-4 text-sm text-gray-600">
                            VCP is designed as an open international standard, facilitating adoption across different regulatory environments.
                        </p>
                    </div>
                </div>
            </div>
        </div>

        <!-- Footer CTA -->
        <div class="bg-gradient-to-r from-slate-800 to-slate-900 text-white rounded-lg shadow-xl p-8 mt-12">
            <div class="text-center">
                <h3 class="text-2xl font-bold mb-3">
                    <i class="fas fa-question-circle mr-2"></i>
                    Need More Information?
                </h3>
                <p class="text-slate-300 mb-6">
                    VeritasChain Standards Organization (VSO) supports building trust infrastructure for the algorithmic age.
                </p>
                <div class="flex flex-wrap justify-center gap-4">
                    <a href="https://veritaschain.org" class="bg-blue-500 hover:bg-blue-600 px-6 py-3 rounded-lg font-semibold transition-colors">
                        <i class="fas fa-home mr-2"></i>Official Site
                    </a>
                    <a href="https://veritaschain.org/docs" class="bg-green-500 hover:bg-green-600 px-6 py-3 rounded-lg font-semibold transition-colors">
                        <i class="fas fa-book mr-2"></i>Technical Specs
                    </a>
                    <a href="mailto:info@veritaschain.org" class="bg-purple-500 hover:bg-purple-600 px-6 py-3 rounded-lg font-semibold transition-colors">
                        <i class="fas fa-envelope mr-2"></i>Contact Us
                    </a>
                </div>
            </div>
        </div>

        <!-- Footer -->
        <div class="text-center text-gray-500 text-sm mt-8 pb-8">
            <p>© 2025 VeritasChain Standards Organization (VSO). All rights reserved.</p>
            <p class="mt-2 italic">"Verify, Don't Trust" — Encoding Trust in the Algorithmic Age</p>
        </div>
    </div>

    <script>
        function toggleFAQ(button) {
            const faqItem = button.parentElement;
            const answer = faqItem.querySelector('.faq-answer');
            const icon = button.querySelector('.faq-icon');
            
            // Close other open FAQs
            document.querySelectorAll('.faq-answer.active').forEach(item => {
                if (item !== answer) {
                    item.classList.remove('active');
                    item.parentElement.querySelector('.faq-icon').classList.remove('rotate');
                }
            });
            
            // Toggle current FAQ
            answer.classList.toggle('active');
            icon.classList.toggle('rotate');
        }
    </script>
</body>
</html>
`
