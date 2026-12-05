import { html } from 'hono/html'

export const faqPage = () => html`
<!DOCTYPE html>
<html data-tw-theme="default" lang="ja">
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
                日本語
                <i class="fas fa-chevron-down text-xs"></i>
            </button>
            <div class="lang-dropdown-content">
                <a href="/faq"><i class="fas fa-globe mr-2"></i>English</a>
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
                    <p class="text-slate-300 text-sm mt-1">よくある質問 (FAQ)</p>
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
                このFAQセクションでは、<strong>VeritasChain Standards Organization (VSO)</strong> が運営する認証プログラム
                <strong class="highlight">「VC-Certified」</strong>に関する、技術的・法的・倫理的な重要事項について回答します。
            </p>
            <div class="mt-4 info-box p-4 rounded-md">
                <p class="text-sm text-gray-700">
                    <i class="fas fa-info-circle text-blue-500 mr-2"></i>
                    <strong>重要:</strong> 毎回説明しがちな質問を事前に解決し、信頼感を高めることを目的としています。
                </p>
            </div>
        </div>

        <!-- Category 1: Scope & Limitations -->
        <div class="mb-6">
            <h2 class="text-2xl font-bold text-gray-800 mb-4 flex items-center gap-3">
                <span class="category-badge badge-scope">
                    <i class="fas fa-chart-line mr-1"></i>範囲と限界
                </span>
                <span>1. 認証の範囲と限界 (Scope & Limitations)</span>
            </h2>
            
            <!-- FAQ Item 1 -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-university text-yellow-600 mr-2"></i>
                            Q. VC-Certifiedを取得している企業は、財務的に安全ですか？(倒産しませんか？)
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="warning-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-amber-900">
                            <i class="fas fa-exclamation-triangle mr-2"></i>
                            A. いいえ、本認証は財務的な健全性を保証するものではありません。
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            <strong class="highlight">VC-Certified</strong>は、対象システムがオープン仕様
                            <strong>「Veritas Chain Protocol (VCP)」</strong>に
                            <strong class="text-blue-600">「技術的に適合していること」</strong>のみを証明するものです。
                        </p>
                        <p class="font-semibold text-gray-800">具体的には、以下の点が数学的・暗号学的に正しいことを検証しています:</p>
                        <ul class="list-disc list-inside space-y-2 ml-4">
                            <li><i class="fas fa-check-circle text-green-500 mr-2"></i>取引データが<strong>改ざん検知可能 (Tamper-evident)</strong> であること</li>
                            <li><i class="fas fa-check-circle text-green-500 mr-2"></i>アルゴリズムの<strong>意思決定プロセス</strong>が記録されていること</li>
                            <li><i class="fas fa-check-circle text-green-500 mr-2"></i>時刻同期や数値精度が規定の<strong>基準 (Tier)</strong> を満たしていること</li>
                        </ul>
                        <div class="warning-box p-4 rounded-md mt-4">
                            <p class="text-sm text-gray-800">
                                <strong><i class="fas fa-ban text-red-500 mr-2"></i>ご注意:</strong> 
                                企業の<strong>支払い能力 (Solvency)</strong>、事業継続性、または投資商品の収益性を
                                <strong>VSOが保証・推奨することは一切ありません。</strong>
                            </p>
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
                            Q. VSOは特定の投資戦略やブローカーを推奨していますか？
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="warning-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-amber-900">
                            <i class="fas fa-times-circle mr-2"></i>
                            A. いいえ、VSOは厳格な「非推奨 (Non-Endorsement) ポリシー」を維持しています。
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            <strong>VSOは中立的な標準化団体です。</strong>
                            認証バッジの発行は、そのシステムが<strong class="highlight">透明性の基準を満たしている</strong>ことを示すものであり、
                            その企業の商品やサービス自体を推奨するものではありません。
                        </p>
                        <p>
                            VSOは<strong class="text-blue-600">ベンダー・ニュートラル</strong>な立場を堅持し、市場全体の健全化を目指しています。
                        </p>
                    </div>
                </div>
            </div>
        </div>

        <!-- Category 2: Data & Privacy -->
        <div class="mb-6">
            <h2 class="text-2xl font-bold text-gray-800 mb-4 flex items-center gap-3">
                <span class="category-badge badge-privacy">
                    <i class="fas fa-lock mr-1"></i>プライバシー
                </span>
                <span>2. データプライバシーとセキュリティ (Data & Privacy)</span>
            </h2>
            
            <!-- FAQ Item 3 -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-user-shield text-blue-600 mr-2"></i>
                            Q. 認証を受けると、顧客の個人情報がVSOや外部に漏れる恐れはありませんか？
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-shield-alt mr-2"></i>
                            A. いいえ、VCP-PRIVACYモジュールにより個人情報は保護されます。
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            VCPの設計思想は<strong class="highlight">「真実 (Veritas) の公開」</strong>と
                            <strong class="highlight">「プライバシーの保護」</strong>を両立させることです。
                        </p>
                        <div class="grid md:grid-cols-2 gap-4 mt-4">
                            <div class="border-l-4 border-blue-500 bg-blue-50 p-4 rounded">
                                <h4 class="font-bold text-blue-900 mb-2">
                                    <i class="fas fa-hashtag mr-2"></i>ハッシュ化
                                </h4>
                                <p class="text-sm text-gray-700">
                                    ブロックチェーンや監査ログに記録されるのは、データの<strong>「ハッシュ値 (指紋)」</strong>であり、
                                    元の個人情報は含まれません。
                                </p>
                            </div>
                            <div class="border-l-4 border-purple-500 bg-purple-50 p-4 rounded">
                                <h4 class="font-bold text-purple-900 mb-2">
                                    <i class="fas fa-trash-alt mr-2"></i>Crypto-shredding
                                </h4>
                                <p class="text-sm text-gray-700">
                                    個人情報 (PII) は、ユーザーごとの固有鍵で暗号化されて記録されます。
                                    <strong>GDPRの「忘れられる権利」</strong>などの削除要請があった場合、
                                    その復号鍵を破棄することで、データの実体を<strong class="text-red-600">数学的に復元不可能</strong>にします。
                                </p>
                            </div>
                        </div>
                        <p class="mt-4 font-semibold text-gray-800">
                            <i class="fas fa-check-double text-green-500 mr-2"></i>
                            したがって、<strong>VSOや第三者が、監査ログから顧客の氏名や住所を特定することは技術的に不可能</strong>です。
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
                            Q. ブロックチェーンに記録されたデータは誰でも見ることができますか？
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-eye mr-2"></i>
                            A. 「検証に必要なデータ」のみが透明化されます。
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            VCP準拠のシステムでは、取引の<strong>ハッシュ値</strong>や
                            <strong>マークルルート (Merkle Root)</strong> がパブリックチェーン等にアンカーされます。
                        </p>
                        <p>
                            これにより、ユーザーは<strong class="highlight">「自分の取引が改ざんされていないか」</strong>を
                            Explorer (探索ツール) で検証できます。
                        </p>
                        <div class="warning-box p-4 rounded-md mt-4">
                            <p class="text-sm text-gray-800">
                                <strong><i class="fas fa-shield-alt text-amber-600 mr-2"></i>保護される情報:</strong>
                                アルゴリズムの具体的なロジック (知的財産) や、他人の詳細な取引内容が丸見えになるわけではありません。
                            </p>
                        </div>
                        <p class="mt-4">
                            VCPは<strong class="text-red-600">「ブラックボックス (中身が見えない)」</strong>と
                            <strong class="text-green-600">「ガラス張り (全て丸見え)」</strong>の間にある、
                            <strong class="highlight text-blue-600">「検証可能な透明性」</strong>を提供します。
                        </p>
                    </div>
                </div>
            </div>
        </div>

        <!-- Category 3: Tiers & Value -->
        <div class="mb-6">
            <h2 class="text-2xl font-bold text-gray-800 mb-4 flex items-center gap-3">
                <span class="category-badge badge-tier">
                    <i class="fas fa-layer-group mr-1"></i>Tier
                </span>
                <span>3. 認証ティアと技術的価値 (Tiers & Value)</span>
            </h2>
            
            <!-- FAQ Item 5 -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-medal text-gray-400 mr-2"></i>
                            Q. Silver Tier (リテール/Prop向け) は、時刻同期が "Best-Effort" ですが、意味はありますか？
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-check-circle mr-2"></i>
                            A. はい、極めて大きな「証明力」を持ちます。
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            <strong>Silver Tier</strong>は原子時計並みの精度 (PTPv2) こそ求めませんが、
                            <strong class="highlight">「事後的な不正の検知可能性」</strong>を提供します。
                        </p>
                        <div class="grid gap-3 mt-4">
                            <div class="flex items-start gap-3 p-3 bg-green-50 border border-green-200 rounded">
                                <i class="fas fa-fingerprint text-green-600 text-xl mt-1"></i>
                                <div>
                                    <h4 class="font-bold text-green-900">UUID v7の順序性</h4>
                                    <p class="text-sm text-gray-700">すべてのイベントには時間順序性を持つIDが付与されます。</p>
                                </div>
                            </div>
                            <div class="flex items-start gap-3 p-3 bg-blue-50 border border-blue-200 rounded">
                                <i class="fas fa-chain-broken text-blue-600 text-xl mt-1"></i>
                                <div>
                                    <h4 class="font-bold text-blue-900">事後改ざんの検知</h4>
                                    <p class="text-sm text-gray-700">データは24時間ごとにブロックチェーンへアンカーされます。</p>
                                </div>
                            </div>
                        </div>
                        <div class="warning-box p-4 rounded-md mt-4">
                            <p class="text-sm text-gray-800">
                                <strong><i class="fas fa-ban text-red-600 mr-2"></i>検知可能になる不正:</strong>
                            </p>
                            <ul class="text-sm text-gray-700 mt-2 space-y-1">
                                <li>• 「後から都合の悪い取引を削除する」</li>
                                <li>• 「過去の日時に偽のデータを挿入する」</li>
                            </ul>
                            <p class="text-sm text-gray-800 mt-2">
                                といった典型的な不正は、<strong>たとえデータベース管理者によるものであっても検知可能</strong>になります。
                            </p>
                        </div>
                        <p class="mt-4 font-semibold text-green-700">
                            <i class="fas fa-star text-yellow-500 mr-2"></i>
                            Silver Tierは、コストを抑えつつ、顧客との<strong>信頼トラブル (言った言わないの水掛け論)</strong> を解決する強力な手段です。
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
                            Q. 導入には既存システムの入れ替えが必要ですか？
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-check-circle mr-2"></i>
                            A. いいえ、「サイドカー」方式での導入が可能です。
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            VCPは、既存の<strong>FIXエンジン</strong>や取引サーバー (MT4/MT5など) を変更することなく、
                            <strong class="highlight">並走して監査ログを生成するアダプター</strong> (SDKやブリッジ) を提供しています。
                        </p>
                        <div class="bg-gradient-to-r from-green-50 to-emerald-50 border border-green-200 p-4 rounded-lg mt-4">
                            <p class="text-sm text-gray-800">
                                <strong><i class="fas fa-code text-green-600 mr-2"></i>リテールブローカー・Prop Firm向け:</strong>
                            </p>
                            <p class="text-sm text-gray-700 mt-2">
                                <code class="bg-white px-2 py-1 rounded border text-green-700">vcp-sidecar-guide</code> リポジトリ（MT4/MT5向けサイドカー統合ガイド、VCP v1.0 参照コード付き）を公開しており、
                                既存環境への影響を最小限に抑えながら認証を取得できます。
                            </p>
                        </div>
                    </div>
                </div>
            </div>

            <!-- FAQ: Prop Firms Silver Tier -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-briefcase text-amber-600 mr-2"></i>
                            Q. プロップファームはSilver Tierを本番環境で使用できますか？
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-check-circle mr-2"></i>
                            A. はい。Silver Tierはベストエフォート同期が許容されるリテール/プロップ環境向けに設計されています。
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            <strong>Silver Tier</strong>はVCPコンプライアンスの主要な利点をすべて提供します：
                        </p>
                        <ul class="list-disc list-inside space-y-1 ml-4">
                            <li>暗号学的に改ざん検知可能なログ</li>
                            <li>UUID v7による時間順序付きイベントログ</li>
                            <li>24時間ごとのブロックチェーンアンカリング</li>
                            <li>遡及的データ操作からの保護</li>
                        </ul>
                        <p class="mt-3">
                            <strong>ミリ秒レベルのタイミング</strong>で十分なプロップファーム（マイクロ秒/ナノ秒のHFTではない）にとって、
                            Silver Tierは<strong class="highlight">コンプライアンス価値と実装コストの優れたバランス</strong>を提供します。
                        </p>
                    </div>
                </div>
            </div>

            <!-- FAQ: Exchanges Platinum Tier -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-exchange-alt text-indigo-600 mr-2"></i>
                            Q. 取引所はPlatinum Tierが必須ですか？
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-info-circle mr-2"></i>
                            A. 厳密には必須ではありませんが、高頻度取引環境では推奨されます。
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            <strong class="text-purple-700">Platinum Tier</strong>は以下を必要とする環境に推奨されます：
                        </p>
                        <div class="grid md:grid-cols-2 gap-3 mt-3">
                            <div class="flex items-start gap-2 p-3 bg-purple-50 border border-purple-200 rounded">
                                <i class="fas fa-clock text-purple-600 mt-1"></i>
                                <div>
                                    <strong class="text-purple-900">PTP v2同期</strong>
                                    <p class="text-sm text-gray-600">マイクロ秒/ナノ秒精度</p>
                                </div>
                            </div>
                            <div class="flex items-start gap-2 p-3 bg-purple-50 border border-purple-200 rounded">
                                <i class="fas fa-bolt text-purple-600 mt-1"></i>
                                <div>
                                    <strong class="text-purple-900">SBEエンコーディング</strong>
                                    <p class="text-sm text-gray-600">高速化のためのシンプルバイナリエンコーディング</p>
                                </div>
                            </div>
                            <div class="flex items-start gap-2 p-3 bg-purple-50 border border-purple-200 rounded">
                                <i class="fas fa-network-wired text-purple-600 mt-1"></i>
                                <div>
                                    <strong class="text-purple-900">FIXエンジン統合</strong>
                                    <p class="text-sm text-gray-600">ネイティブプロトコルサポート</p>
                                </div>
                            </div>
                            <div class="flex items-start gap-2 p-3 bg-purple-50 border border-purple-200 rounded">
                                <i class="fas fa-key text-purple-600 mt-1"></i>
                                <div>
                                    <strong class="text-purple-900">HSM鍵管理</strong>
                                    <p class="text-sm text-gray-600">ハードウェアセキュリティモジュール</p>
                                </div>
                            </div>
                        </div>
                        <p class="mt-3 text-sm text-gray-600">
                            組織は運用要件に合ったTierを選択できます。
                        </p>
                    </div>
                </div>
            </div>
        </div>

        <!-- Category 4: Governance & Future -->
        <div class="mb-6">
            <h2 class="text-2xl font-bold text-gray-800 mb-4 flex items-center gap-3">
                <span class="category-badge badge-governance">
                    <i class="fas fa-balance-scale mr-1"></i>ガバナンス
                </span>
                <span>4. ガバナンスと将来性 (Governance & Future)</span>
            </h2>
            
            <!-- FAQ Item 7 -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-atom text-purple-600 mr-2"></i>
                            Q. 将来、量子コンピュータが登場したらセキュリティは破られませんか？
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-rocket mr-2"></i>
                            A. VCPは「Crypto Agility (暗号学的敏捷性)」を備えており、対策済みです。
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            現在は高速な<strong class="text-blue-600">「Ed25519」署名</strong>をデフォルトとしていますが、
                            仕様レベルで<strong class="highlight">ポスト量子暗号 (PQC)</strong> への移行パスを定義しています。
                        </p>
                        <div class="bg-gradient-to-r from-purple-50 to-indigo-50 border border-purple-200 p-4 rounded-lg mt-4">
                            <h4 class="font-bold text-purple-900 mb-2">
                                <i class="fas fa-road mr-2"></i>将来の移行パス
                            </h4>
                            <p class="text-sm text-gray-700">
                                将来的に量子コンピュータの脅威が現実化した際は、NIST標準の
                                <strong class="text-purple-700">「Dilithium」アルゴリズム</strong>などへ
                                <strong>シームレスにアップグレード</strong>を行い、
                                記録の真正性を未来にわたって保護します。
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
                            Q. EU AI法 (EU AI Act) への対応は含まれていますか？
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-check-circle mr-2"></i>
                            A. はい、プロトコルレベルで対応しています。
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            VCPの拡張モジュール<strong class="text-blue-600"> VCP-GOV</strong> は、
                            AIアルゴリズムの意思決定要因 (Decision Factors) やリスク分類、
                            人間による監視記録 (Human Oversight) を保存するフィールドを備えています。
                        </p>
                        <div class="bg-gradient-to-r from-blue-50 to-sky-50 border border-blue-200 p-4 rounded-lg mt-4">
                            <p class="text-sm text-gray-800">
                                <strong><i class="fas fa-shield-alt text-blue-600 mr-2"></i>コンプライアンスサポート:</strong>
                            </p>
                            <p class="text-sm text-gray-700 mt-2">
                                これにより、<strong>高リスクAIシステム</strong>に求められる
                                <strong class="highlight">透明性と記録保持要件の遵守</strong>を強力にサポートします。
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
                    <i class="fas fa-clipboard-check mr-1"></i>プロセス
                </span>
                <span>5. 認証プロセスとコンプライアンス</span>
            </h2>
            
            <!-- FAQ: Is certification mandatory? -->
            <div class="bg-white rounded-lg shadow-md mb-4 faq-item">
                <button class="w-full text-left p-6 flex items-start justify-between gap-4" onclick="toggleFAQ(this)">
                    <div class="flex-1">
                        <h3 class="text-lg font-semibold text-gray-800 mb-2">
                            <i class="fas fa-question-circle text-red-600 mr-2"></i>
                            Q. VCPを使用するにはVC-Certified認証は必須ですか？
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-times-circle mr-2"></i>
                            A. いいえ。VC-Certifiedは任意であり、VeritasChain Protocol (VCP) の実装に必須ではありません。
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            組織はオープンスタンダードライセンスの下で、認証の有無にかかわらず<strong>自由にVCPを導入</strong>できます。
                        </p>
                        <div class="bg-gradient-to-r from-blue-50 to-sky-50 border border-blue-200 p-4 rounded-lg mt-4">
                            <p class="text-sm text-gray-800">
                                <strong><i class="fas fa-unlock text-blue-600 mr-2"></i>オープンスタンダード:</strong>
                            </p>
                            <p class="text-sm text-gray-700 mt-2">
                                VCPは<strong class="highlight">オープンな国際標準</strong>として設計されています。
                                認証は第三者による検証を提供しますが、実装の前提条件ではありません。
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
                            Q. VC-Certifiedは法的・財務・規制監査の代わりになりますか？
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="warning-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-amber-900">
                            <i class="fas fa-exclamation-triangle mr-2"></i>
                            A. いいえ。VC-CertifiedはVCPへの技術的準拠のみを評価します。
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            以下の<strong class="text-red-600">代替にはなりません</strong>：
                        </p>
                        <ul class="list-disc list-inside space-y-1 ml-4">
                            <li>法定財務監査</li>
                            <li>ライセンス要件</li>
                            <li>規制当局による審査</li>
                            <li>法的コンプライアンスレビュー</li>
                        </ul>
                        <div class="warning-box p-4 rounded-md mt-4">
                            <p class="text-sm text-gray-800">
                                <strong><i class="fas fa-info-circle text-amber-600 mr-2"></i>重要な区別:</strong>
                            </p>
                            <p class="text-sm text-gray-700 mt-2">
                                VC-Certifiedは<strong>技術的コンプライアンス認証</strong>であり、規制ライセンスや財務監査ではありません。
                                組織は必要なすべての規制・財務コンプライアンスを独自に維持する必要があります。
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
                            Q. 認証にはどのくらいの期間がかかりますか？
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-clock mr-2"></i>
                            A. 認証プロセスは2〜6週間以内に完了するよう設計されています。
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            期間は以下の要因によって異なります：
                        </p>
                        <div class="grid md:grid-cols-3 gap-3 mt-3">
                            <div class="flex flex-col items-center p-4 bg-teal-50 border border-teal-200 rounded-lg text-center">
                                <i class="fas fa-layer-group text-teal-600 text-2xl mb-2"></i>
                                <strong class="text-teal-900">統合の深さ</strong>
                                <p class="text-xs text-gray-600 mt-1">システム統合の複雑さ</p>
                            </div>
                            <div class="flex flex-col items-center p-4 bg-teal-50 border border-teal-200 rounded-lg text-center">
                                <i class="fas fa-database text-teal-600 text-2xl mb-2"></i>
                                <strong class="text-teal-900">ログ量</strong>
                                <p class="text-xs text-gray-600 mt-1">検証するデータ量</p>
                            </div>
                            <div class="flex flex-col items-center p-4 bg-teal-50 border border-teal-200 rounded-lg text-center">
                                <i class="fas fa-tools text-teal-600 text-2xl mb-2"></i>
                                <strong class="text-teal-900">技術的準備状況</strong>
                                <p class="text-xs text-gray-600 mt-1">既存のVCP実装</p>
                            </div>
                        </div>
                        <p class="mt-4 text-sm text-gray-600">
                            既存のVCP実装を持つ組織は、通常より早く認証を完了できます。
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
                            Q. 認証が対象としないものは何ですか？
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="warning-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-amber-900">
                            <i class="fas fa-exclamation-circle mr-2"></i>
                            A. VC-Certifiedは技術的なVCPコンプライアンスのみに焦点を当てています。
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            <strong class="text-red-600">VC-Certifiedが評価しない項目：</strong>
                        </p>
                        <div class="grid md:grid-cols-2 gap-3 mt-3">
                            <div class="flex items-center gap-2 p-3 bg-red-50 border border-red-200 rounded">
                                <i class="fas fa-times-circle text-red-500"></i>
                                <span>財務健全性</span>
                            </div>
                            <div class="flex items-center gap-2 p-3 bg-red-50 border border-red-200 rounded">
                                <i class="fas fa-times-circle text-red-500"></i>
                                <span>取引戦略の品質</span>
                            </div>
                            <div class="flex items-center gap-2 p-3 bg-red-50 border border-red-200 rounded">
                                <i class="fas fa-times-circle text-red-500"></i>
                                <span>収益性やリターン</span>
                            </div>
                            <div class="flex items-center gap-2 p-3 bg-red-50 border border-red-200 rounded">
                                <i class="fas fa-times-circle text-red-500"></i>
                                <span>リスク許容度の適切性</span>
                            </div>
                            <div class="flex items-center gap-2 p-3 bg-red-50 border border-red-200 rounded">
                                <i class="fas fa-times-circle text-red-500"></i>
                                <span>事業パフォーマンス</span>
                            </div>
                            <div class="flex items-center gap-2 p-3 bg-red-50 border border-red-200 rounded">
                                <i class="fas fa-times-circle text-red-500"></i>
                                <span>AML/KYCコンプライアンス</span>
                            </div>
                            <div class="flex items-center gap-2 p-3 bg-red-50 border border-red-200 rounded md:col-span-2">
                                <i class="fas fa-times-circle text-red-500"></i>
                                <span>顧客資金の取扱いやカストディ慣行</span>
                            </div>
                        </div>
                        <div class="info-box p-4 rounded-md mt-4">
                            <p class="text-sm text-gray-800">
                                <strong><i class="fas fa-check-circle text-blue-600 mr-2"></i>対象とするもの：</strong>
                                VCP仕様への技術的準拠—データの完全性、暗号学的正確性、監査証跡の不変性を確保します。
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
                            Q. VSOはVC-Certified認証を取り消すことができますか？
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="warning-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-amber-900">
                            <i class="fas fa-gavel mr-2"></i>
                            A. はい。特定の条件下で認証が取り消される場合があります。
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            <strong>取り消しの根拠となる事項：</strong>
                        </p>
                        <div class="space-y-2 mt-3">
                            <div class="flex items-start gap-3 p-3 bg-red-50 border-l-4 border-red-500 rounded-r">
                                <i class="fas fa-edit text-red-600 mt-1"></i>
                                <div>
                                    <strong class="text-red-900">ログの改ざん</strong>
                                    <p class="text-sm text-gray-600">監査ログの改ざんまたは偽造</p>
                                </div>
                            </div>
                            <div class="flex items-start gap-3 p-3 bg-red-50 border-l-4 border-red-500 rounded-r">
                                <i class="fas fa-trash-alt text-red-600 mt-1"></i>
                                <div>
                                    <strong class="text-red-900">モジュールの削除</strong>
                                    <p class="text-sm text-gray-600">認証後にVCP必須モジュールを削除</p>
                                </div>
                            </div>
                            <div class="flex items-start gap-3 p-3 bg-red-50 border-l-4 border-red-500 rounded-r">
                                <i class="fas fa-robot text-red-600 mt-1"></i>
                                <div>
                                    <strong class="text-red-900">AIメタデータの偽造</strong>
                                    <p class="text-sm text-gray-600">AIガバナンスメタデータ（VCP-GOV）の偽造</p>
                                </div>
                            </div>
                            <div class="flex items-start gap-3 p-3 bg-red-50 border-l-4 border-red-500 rounded-r">
                                <i class="fas fa-unlink text-red-600 mt-1"></i>
                                <div>
                                    <strong class="text-red-900">検証失敗</strong>
                                    <p class="text-sm text-gray-600">暗号学的検証に失敗する監査証明</p>
                                </div>
                            </div>
                            <div class="flex items-start gap-3 p-3 bg-red-50 border-l-4 border-red-500 rounded-r">
                                <i class="fas fa-exclamation-triangle text-red-600 mt-1"></i>
                                <div>
                                    <strong class="text-red-900">ポリシー違反</strong>
                                    <p class="text-sm text-gray-600">VSO非推奨ポリシーの重大な違反</p>
                                </div>
                            </div>
                        </div>
                        <div class="bg-gradient-to-r from-slate-100 to-slate-200 p-4 rounded-lg mt-4">
                            <p class="text-sm text-gray-800">
                                <strong><i class="fas fa-shield-alt text-slate-600 mr-2"></i>完全性の保証:</strong>
                            </p>
                            <p class="text-sm text-gray-700 mt-2">
                                この取り消しポリシーにより、<strong class="highlight">VC-Certifiedが真の技術的コンプライアンスのマークとしての完全性を維持</strong>できます。
                                組織はVCP基準を継続的に遵守する必要があります。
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
                            Q. 認証は国際的に認められますか？
                        </h3>
                    </div>
                    <i class="fas fa-chevron-down text-gray-400 faq-icon mt-1"></i>
                </button>
                <div class="faq-answer px-6 pb-6">
                    <div class="info-box p-4 rounded-md mb-4">
                        <p class="text-sm font-bold text-blue-900">
                            <i class="fas fa-handshake mr-2"></i>
                            A. VC-Certifiedは現時点で正式な国際的承認を受けていません。VSOは相互運用性の促進のため、規制、学術、技術コミュニティとの対話を求めています。
                        </p>
                    </div>
                    <div class="text-gray-700 leading-relaxed space-y-3">
                        <p>
                            <strong class="highlight">VC-Certifiedは規制ライセンスではありません</strong>が、
                            様々な法域でコンプライアンス文書をサポートする場合があります。
                        </p>
                        <div class="grid md:grid-cols-3 gap-3 mt-4">
                            <div class="flex flex-col items-center p-4 bg-blue-50 border border-blue-200 rounded-lg text-center">
                                <i class="fas fa-university text-blue-600 text-2xl mb-2"></i>
                                <strong class="text-blue-900 text-sm">規制機関</strong>
                                <p class="text-xs text-gray-600 mt-1">金融規制当局との連携</p>
                            </div>
                            <div class="flex flex-col items-center p-4 bg-blue-50 border border-blue-200 rounded-lg text-center">
                                <i class="fas fa-graduation-cap text-blue-600 text-2xl mb-2"></i>
                                <strong class="text-blue-900 text-sm">学術パートナー</strong>
                                <p class="text-xs text-gray-600 mt-1">研究協力</p>
                            </div>
                            <div class="flex flex-col items-center p-4 bg-blue-50 border border-blue-200 rounded-lg text-center">
                                <i class="fas fa-cogs text-blue-600 text-2xl mb-2"></i>
                                <strong class="text-blue-900 text-sm">技術標準</strong>
                                <p class="text-xs text-gray-600 mt-1">業界間の相互運用性</p>
                            </div>
                        </div>
                        <p class="mt-4 text-sm text-gray-600">
                            VCPはオープンな国際標準として設計されており、異なる規制環境での採用を促進します。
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
                    さらに詳しい情報が必要ですか？
                </h3>
                <p class="text-slate-300 mb-6">
                    VeritasChain Standards Organization (VSO) は、アルゴリズム時代の信頼基盤構築を支援します。
                </p>
                <div class="flex flex-wrap justify-center gap-4">
                    <a href="https://veritaschain.org" class="bg-blue-500 hover:bg-blue-600 px-6 py-3 rounded-lg font-semibold transition-colors">
                        <i class="fas fa-home mr-2"></i>公式サイト
                    </a>
                    <a href="https://veritaschain.org/docs" class="bg-green-500 hover:bg-green-600 px-6 py-3 rounded-lg font-semibold transition-colors">
                        <i class="fas fa-book mr-2"></i>技術仕様書
                    </a>
                    <a href="mailto:info@veritaschain.org" class="bg-purple-500 hover:bg-purple-600 px-6 py-3 rounded-lg font-semibold transition-colors">
                        <i class="fas fa-envelope mr-2"></i>お問い合わせ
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
