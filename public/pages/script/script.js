const CategoryMeta = {
    web: { Label: "Web", Icon: "fa-globe" },
    network: { Label: "Network", Icon: "fa-network-wired" },
    binary: { Label: "Binary", Icon: "fa-file-code" },
    debug: { Label: "Debug", Icon: "fa-bug" },
    crypto: { Label: "Crypto", Icon: "fa-key" },
    system: { Label: "System", Icon: "fa-server" },
    developer: { Label: "Developer", Icon: "fa-code" }
};

const SectionLabels = {
    Overview: "Overview",
    Installation: "Installation",
    QuickStart: "Quick Start",
    ToolsCatalog: "Tool Reference",
    Structure: "Structure",
    Conventions: "Conventions",
    ResponsibleUse: "Responsible Use"
};

const ToolRegistry = [
    {
        Name: "UniformResourceLocatorEncoder",
        Category: "web",
        Description: "Encode, decode, and dissect web addresses (URL).",
        Requirements: "Python 3.8+ (standard library only).",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Percent encode",
                Command:
                    'python web/UniformResourceLocatorEncoder/UniformResourceLocatorEncoder.py Encode --Text "hello world & more"'
            },
            {
                Label: "Form encoding (spaces become +)",
                Command:
                    'python web/UniformResourceLocatorEncoder/UniformResourceLocatorEncoder.py Encode --Text "hello world" --Plus'
            },
            {
                Label: "Decode",
                Command:
                    'python web/UniformResourceLocatorEncoder/UniformResourceLocatorEncoder.py Decode --Text "hello%20world"'
            },
            {
                Label: "Break address into parts",
                Command:
                    'python web/UniformResourceLocatorEncoder/UniformResourceLocatorEncoder.py Parse --Text "https://example.com:8443/search?q=arsenal&page=2"'
            }
        ],
        Notes: [
            '--Safe "/:" keeps the listed characters unencoded.',
            "Input can also come from --File or a pipe."
        ]
    },
    {
        Name: "JavaScriptObjectNotationWebTokenInspector",
        Category: "web",
        Description:
            "Decode JSON Web Tokens, check time claims, and verify HMAC signatures.",
        Requirements: "Python 3.8+ (standard library only).",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Decode a token",
                Command:
                    "python web/JavaScriptObjectNotationWebTokenInspector/JavaScriptObjectNotationWebTokenInspector.py --File token.txt"
            },
            {
                Label: "Verify HMAC signature",
                Command:
                    "python web/JavaScriptObjectNotationWebTokenInspector/JavaScriptObjectNotationWebTokenInspector.py --File token.txt --SecretVariable TokenSecret"
            },
            {
                Label: "JSON output",
                Command:
                    "python web/JavaScriptObjectNotationWebTokenInspector/JavaScriptObjectNotationWebTokenInspector.py --File token.txt --Structured"
            }
        ],
        Notes: [
            "Signature verification supports HS256, HS384, and HS512. RS and ES tokens are decoded but not verified.",
            "Exit code is 1 when the signature is invalid.",
            "Decoding is not verification: never trust claims from an unverified token."
        ]
    },
    {
        Name: "SecurityHeaderAnalyzer",
        Category: "web",
        Description:
            "Audit the HTTP security headers and cookie flags of a website.",
        Requirements: "Python 3.8+ (standard library only).",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Audit a site",
                Command:
                    "python web/SecurityHeaderAnalyzer/SecurityHeaderAnalyzer.py https://example.com"
            },
            {
                Label: "JSON output with custom timeout",
                Command:
                    "python web/SecurityHeaderAnalyzer/SecurityHeaderAnalyzer.py https://example.com --Timeout 20 --Structured"
            }
        ],
        Notes: [
            "Checks HSTS, CSP, content type options, frame protection, referrer policy, permissions policy, and cookie flags.",
            "Redirects are followed and the final response is evaluated.",
            "The score counts header presence. It does not prove that a policy is strong."
        ]
    },
    {
        Name: "WellKnownFileInspector",
        Category: "web",
        Description:
            "Inspect robots.txt, security.txt, and sitemap.xml of a website.",
        Requirements: "Python 3.8+ (standard library only).",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Inspect a site",
                Command:
                    "python web/WellKnownFileInspector/WellKnownFileInspector.py https://example.com"
            }
        ],
        Notes: [
            "Reads robots.txt, /.well-known/security.txt, and sitemap.xml (first 512 KiB each).",
            "Only the scheme and host of the address are used."
        ]
    },
    {
        Name: "PortScanner",
        Category: "network",
        Description:
            "Multithreaded TCP connect port scanner with optional banner grabbing.",
        Requirements: "Python 3.8+ (standard library only).",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Scan common ports",
                Command: "python network/PortScanner/PortScanner.py 127.0.0.1"
            },
            {
                Label: "Scan range and grab banners",
                Command:
                    "python network/PortScanner/PortScanner.py 127.0.0.1 --Ports 20-25,80,443 --Banner"
            },
            {
                Label: "Gentle scan with JSON output",
                Command:
                    "python network/PortScanner/PortScanner.py 127.0.0.1 --Ports 1-1024 --Workers 50 --Timeout 2 --Structured"
            }
        ],
        Notes: [
            "TCP connect scan, no root privileges required.",
            "Scan only systems you own or are authorized to test."
        ]
    },
    {
        Name: "DomainNameResolver",
        Category: "network",
        Description:
            "Resolve host names, reverse addresses, and query DNS records.",
        Requirements: "Python 3.8+ (standard library only).",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Resolve with system resolver",
                Command:
                    "python network/DomainNameResolver/DomainNameResolver.py Lookup example.com"
            },
            {
                Label: "Reverse lookup",
                Command:
                    "python network/DomainNameResolver/DomainNameResolver.py Reverse 1.1.1.1"
            },
            {
                Label: "Query mail records",
                Command:
                    "python network/DomainNameResolver/DomainNameResolver.py Records example.com --Type MX"
            }
        ],
        Notes: [
            "Records uses Cloudflare DNS over HTTPS, so the queried name is sent to Cloudflare. Use Lookup for internal names.",
            "Supported types: A, AAAA, CNAME, MX, NS, TXT, SOA, CAA."
        ]
    },
    {
        Name: "SubnetCalculator",
        Category: "network",
        Description:
            "Calculate IPv4 and IPv6 subnet boundaries, splits, and membership.",
        Requirements: "Python 3.8+ (standard library only).",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Summarize a network",
                Command:
                    "python network/SubnetCalculator/SubnetCalculator.py 192.168.1.10/24"
            },
            {
                Label: "Split into smaller networks",
                Command:
                    "python network/SubnetCalculator/SubnetCalculator.py 10.0.0.0/24 --Split 26"
            },
            {
                Label: "Check membership",
                Command:
                    "python network/SubnetCalculator/SubnetCalculator.py 10.0.0.0/8 --Contains 10.20.30.40"
            },
            {
                Label: "IPv6 subnet",
                Command:
                    "python network/SubnetCalculator/SubnetCalculator.py 2001:db8::/48"
            }
        ],
        Notes: [
            "--Split lists at most 256 subnets and always reports the total count."
        ]
    },
    {
        Name: "CertificateInspector",
        Category: "network",
        Description:
            "Inspect the TLS certificate, protocol, and cipher of a server.",
        Requirements: "Python 3.8+ (standard library only).",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Inspect a server",
                Command:
                    "python network/CertificateInspector/CertificateInspector.py example.com"
            },
            {
                Label: "Custom port and private CA",
                Command:
                    "python network/CertificateInspector/CertificateInspector.py internal.lab --Port 8443 --AuthorityFile ca.pem"
            }
        ],
        Notes: [
            "Exit code is 1 when the certificate is not trusted; the reason and fingerprint are still shown.",
            "Subject details are reported for trusted certificates only."
        ]
    },
    {
        Name: "HexDumper",
        Category: "binary",
        Description: "Dump binary data as hexadecimal and restore it back.",
        Requirements: "Python 3.8+ (standard library only).",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Dump a file",
                Command:
                    "python binary/HexDumper/HexDumper.py Dump --File sample.bin"
            },
            {
                Label: "Dump a slice",
                Command:
                    "python binary/HexDumper/HexDumper.py Dump --File sample.bin --Offset 64 --Length 128"
            },
            {
                Label: "Plain hexadecimal",
                Command:
                    'python binary/HexDumper/HexDumper.py Dump --Text "Arsenal" --Plain'
            },
            {
                Label: "Restore bytes from hex",
                Command:
                    'python binary/HexDumper/HexDumper.py Restore --Text "41 72 73 65 6e 61 6c" --Output restored.bin'
            }
        ],
        Notes: [
            "Restore accepts plain hexadecimal. Use Dump --Plain for round trips."
        ]
    },
    {
        Name: "StringExtractor",
        Category: "binary",
        Description:
            "Extract readable strings and indicators from binary files.",
        Requirements: "Python 3.8+ (standard library only).",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "All ASCII and UTF-16 strings",
                Command:
                    "python binary/StringExtractor/StringExtractor.py --File sample.bin"
            },
            {
                Label: "Filter unique URLs",
                Command:
                    "python binary/StringExtractor/StringExtractor.py --File sample.bin --Match UniformResourceLocator --Unique"
            },
            {
                Label: "Long strings with offsets",
                Command:
                    "python binary/StringExtractor/StringExtractor.py --File sample.bin --MinimumLength 10 --Offsets"
            }
        ],
        Notes: [
            "Filters: UniformResourceLocator, InternetProtocolAddress, Email.",
            "Large files are memory mapped."
        ]
    },
    {
        Name: "FileIdentifier",
        Category: "binary",
        Description:
            "Identify file types by magic bytes and report hashes and entropy.",
        Requirements: "Python 3.8+ (standard library only).",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Identify files",
                Command:
                    "python binary/FileIdentifier/FileIdentifier.py sample.bin README.md"
            },
            {
                Label: "JSON output",
                Command:
                    "python binary/FileIdentifier/FileIdentifier.py sample.bin --Structured"
            }
        ],
        Notes: [
            "Entropy above 7.2 bits per byte usually means compressed or encrypted content.",
            "MD5 and SHA1 are included for indicator lookups, not for security."
        ]
    },
    {
        Name: "ExecutableHeaderParser",
        Category: "binary",
        Description:
            "Parse ELF, PE, and Mach-O headers and report binary hardening features.",
        Requirements: "Python 3.8+ (standard library only).",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Parse Linux or Android binary",
                Command:
                    "python binary/ExecutableHeaderParser/ExecutableHeaderParser.py /bin/ls"
            },
            {
                Label: "Parse Windows binary as JSON",
                Command:
                    "python binary/ExecutableHeaderParser/ExecutableHeaderParser.py program.exe --Structured"
            }
        ],
        Notes: [
            "ELF: PIE, non executable stack, RELRO, stack canary (heuristic).",
            "PE: ASLR, high entropy addresses, DEP, Control Flow Guard, writable and executable sections.",
            "Mach-O: PIE and stack execution flags, plus universal binary architectures."
        ]
    },
    {
        Name: "AndroidDebugBridgeRemote",
        Category: "debug",
        Description:
            "Manage and debug your Android devices remotely through ADB.",
        Requirements: "Python 3.8+ and Android platform tools (adb in PATH).",
        DependencyType: "external",
        Examples: [
            {
                Label: "List devices",
                Command:
                    "python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py Devices"
            },
            {
                Label: "Pair wireless debugging (Android 11+)",
                Command:
                    "python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py Pair 192.168.1.20:37123 123456"
            },
            {
                Label: "Connect remotely",
                Command:
                    "python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py Connect 192.168.1.20:5555"
            },
            {
                Label: "Enable wireless over USB",
                Command:
                    "python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py EnableWireless --Port 5555"
            },
            {
                Label: "Device information",
                Command:
                    "python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py Information"
            },
            {
                Label: "Capture screenshot",
                Command:
                    "python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py Screenshot --Output screen.png"
            },
            {
                Label: "Recent errors in Logcat",
                Command:
                    'python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py Logcat --Lines 500 --Filter "*:E"'
            },
            {
                Label: "Install APK",
                Command:
                    "python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py Install application.apk"
            },
            {
                Label: "Run shell command",
                Command:
                    "python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py Shell pm list packages -3"
            },
            {
                Label: "Select device serial",
                Command:
                    "python debug/AndroidDebugBridgeRemote/AndroidDebugBridgeRemote.py --Serial 192.168.1.20:5555 Information"
            }
        ],
        Notes: [
            "The device must have USB or wireless debugging enabled and must approve this computer.",
            "--Serial goes before the command name.",
            "Run Disconnect when finished and do not leave network debugging enabled on untrusted networks."
        ]
    },
    {
        Name: "LogAnalyzer",
        Category: "debug",
        Description:
            "Summarize log levels, addresses, HTTP status codes, and failed logins.",
        Requirements: "Python 3.8+ (standard library only).",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Summarize a log",
                Command:
                    "python debug/LogAnalyzer/LogAnalyzer.py --File server.log"
            },
            {
                Label: "Filter matching lines",
                Command:
                    'python debug/LogAnalyzer/LogAnalyzer.py --File server.log --Pattern "sshd" --Top 5'
            },
            {
                Label: "JSON output",
                Command:
                    "python debug/LogAnalyzer/LogAnalyzer.py --File server.log --Structured"
            }
        ],
        Notes: [
            "Reads the log line by line, so large files are fine.",
            "Accepts piped input such as journalctl."
        ]
    },
    {
        Name: "ListeningPortInspector",
        Category: "debug",
        Description:
            "Show which ports are listening on this device and which process owns them.",
        Requirements: "Python 3.8+ and one of ss, lsof, or Windows netstat.",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Show all listening ports",
                Command:
                    "python debug/ListeningPortInspector/ListeningPortInspector.py"
            },
            {
                Label: "Find owner of a port",
                Command:
                    "python debug/ListeningPortInspector/ListeningPortInspector.py --Port 8080"
            }
        ],
        Notes: [
            "Process names may require elevated privileges.",
            "Recent Android versions restrict socket information without root."
        ]
    },
    {
        Name: "BaseEncoder",
        Category: "crypto",
        Description:
            "Encode and decode Base16, Base32, Base64, web-safe Base64, and Base85.",
        Requirements: "Python 3.8+ (standard library only).",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Encode text",
                Command:
                    'python crypto/BaseEncoder/BaseEncoder.py Encode --Text "Arsenal"'
            },
            {
                Label: "Decode text",
                Command:
                    'python crypto/BaseEncoder/BaseEncoder.py Decode --Text "QXJzZW5hbA=="'
            },
            {
                Label: "Web-safe Base64 of file",
                Command:
                    "python crypto/BaseEncoder/BaseEncoder.py Encode --Scheme Base64WebSafe --File sample.bin --Output sample.txt"
            }
        ],
        Notes: [
            "Schemes: Base16, Base32, Base64, Base64WebSafe, Base85.",
            "Encoding is not encryption."
        ]
    },
    {
        Name: "DataEncryptor",
        Category: "crypto",
        Description:
            "Encrypt and decrypt text or files with AES-256-GCM and a Scrypt password key.",
        Requirements:
            "Python 3.8+ and cryptography (pip install -r requirements.txt).",
        DependencyType: "external",
        Examples: [
            {
                Label: "Encrypt a file",
                Command:
                    "python crypto/DataEncryptor/DataEncryptor.py Encrypt --File sample.bin --Output sample.encrypted"
            },
            {
                Label: "Decrypt a file",
                Command:
                    "python crypto/DataEncryptor/DataEncryptor.py Decrypt --File sample.encrypted --Output recovered.bin"
            },
            {
                Label: "Encrypt text to Base64",
                Command:
                    'python crypto/DataEncryptor/DataEncryptor.py Encrypt --Text "secret message" --Armor'
            },
            {
                Label: "Non-interactive encryption",
                Command:
                    "python crypto/DataEncryptor/DataEncryptor.py Encrypt --File sample.bin --Output backup.encrypted --PasswordVariable ArsenalPassword"
            }
        ],
        Notes: [
            "AES-256-GCM with a Scrypt derived key (N=32768, r=8, p=1), random salt and nonce per message.",
            "The password is never accepted as a command line value, to keep it out of shell history.",
            "Data is processed in memory. There is no password recovery."
        ]
    },
    {
        Name: "HashGenerator",
        Category: "crypto",
        Description:
            "Generate and verify file or text hashes, including keyed HMAC.",
        Requirements: "Python 3.8+ (standard library only).",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Hash text",
                Command:
                    'python crypto/HashGenerator/HashGenerator.py Generate --Text "Arsenal"'
            },
            {
                Label: "All algorithms for file",
                Command:
                    "python crypto/HashGenerator/HashGenerator.py Generate --File sample.bin --Algorithm All"
            },
            {
                Label: "Verify digest",
                Command:
                    "python crypto/HashGenerator/HashGenerator.py Verify --File sample.bin --Expected PASTE_DIGEST_HERE"
            },
            {
                Label: "Keyed HMAC",
                Command:
                    'python crypto/HashGenerator/HashGenerator.py Generate --Text "payload" --KeyVariable SigningKey'
            }
        ],
        Notes: [
            "Verify exits with code 1 on mismatch.",
            "MD5 and SHA1 are broken for security purposes."
        ]
    },
    {
        Name: "SecretGenerator",
        Category: "crypto",
        Description:
            "Generate strong passwords, random tokens, and unique identifiers.",
        Requirements: "Python 3.8+ (standard library only).",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Generate password",
                Command:
                    "python crypto/SecretGenerator/SecretGenerator.py Password --Length 24"
            },
            {
                Label: "Multiple passwords without symbols",
                Command:
                    "python crypto/SecretGenerator/SecretGenerator.py Password --Count 5 --NoSymbols"
            },
            {
                Label: "Generate API token",
                Command:
                    "python crypto/SecretGenerator/SecretGenerator.py Token --Bytes 48 --Format Base64WebSafe"
            },
            {
                Label: "Generate unique IDs",
                Command:
                    "python crypto/SecretGenerator/SecretGenerator.py Identifier --Count 3"
            }
        ],
        Notes: [
            "Uses the secrets module, which draws from the operating system random source."
        ]
    },
    {
        Name: "DeviceInformation",
        Category: "system",
        Description:
            "Show operating system, processor, memory, storage, network, and battery statistics.",
        Requirements:
            "Python 3.8+ (standard library only). Termux battery requires termux-api.",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Show statistics",
                Command: "python system/DeviceInformation/DeviceInformation.py"
            },
            {
                Label: "JSON output",
                Command:
                    "python system/DeviceInformation/DeviceInformation.py --Structured"
            }
        ],
        Notes: [
            "Works on Linux, macOS, Windows, and Termux.",
            "Values the platform does not expose are shown as NotAvailable."
        ]
    },
    {
        Name: "DirectoryAnalyzer",
        Category: "system",
        Description:
            "Find the largest files and the space used by each file extension.",
        Requirements: "Python 3.8+ (standard library only).",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Analyze current folder",
                Command:
                    "python system/DirectoryAnalyzer/DirectoryAnalyzer.py ."
            },
            {
                Label: "Top 25 entries as JSON",
                Command:
                    "python system/DirectoryAnalyzer/DirectoryAnalyzer.py . --Top 25 --Structured"
            }
        ],
        Notes: ["Symbolic links are skipped and unreadable items are counted."]
    },
    {
        Name: "QuickResponseGenerator",
        Category: "developer",
        Description:
            "Generate QR codes in the terminal or as PNG and SVG images.",
        Requirements:
            "Python 3.8+ and qrcode (pip install -r requirements.txt).",
        DependencyType: "external",
        Examples: [
            {
                Label: "Show in terminal",
                Command:
                    'python developer/QuickResponseGenerator/QuickResponseGenerator.py --Text "https://example.com"'
            },
            {
                Label: "Light terminal background",
                Command:
                    'python developer/QuickResponseGenerator/QuickResponseGenerator.py --Text "https://example.com" --Invert'
            },
            {
                Label: "Save PNG image",
                Command:
                    'python developer/QuickResponseGenerator/QuickResponseGenerator.py --Text "https://example.com" --Output code.png --Scale 12'
            },
            {
                Label: "Save SVG image",
                Command:
                    'python developer/QuickResponseGenerator/QuickResponseGenerator.py --Text "https://example.com" --Output code.svg --Correction High'
            }
        ],
        Notes: [
            "PNG output is written by the tool itself, so Pillow is not required."
        ]
    },
    {
        Name: "JavaScriptObjectNotationFormatter",
        Category: "developer",
        Description: "Format, minify, and strictly validate JSON documents.",
        Requirements: "Python 3.8+ (standard library only).",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Pretty print",
                Command:
                    "python developer/JavaScriptObjectNotationFormatter/JavaScriptObjectNotationFormatter.py Format --File data.json --SortKeys"
            },
            {
                Label: "Minify",
                Command:
                    "python developer/JavaScriptObjectNotationFormatter/JavaScriptObjectNotationFormatter.py Minify --File data.json --Output data.minimum.json"
            },
            {
                Label: "Strict validation",
                Command:
                    "python developer/JavaScriptObjectNotationFormatter/JavaScriptObjectNotationFormatter.py Validate --File data.json"
            }
        ],
        Notes: ["Duplicate keys, NaN, and Infinity are rejected."]
    },
    {
        Name: "TimestampConverter",
        Category: "developer",
        Description:
            "Convert between Unix timestamps and ISO 8601 date and time.",
        Requirements: "Python 3.8+ (standard library only).",
        DependencyType: "stdlib",
        Examples: [
            {
                Label: "Current time",
                Command:
                    "python developer/TimestampConverter/TimestampConverter.py Now"
            },
            {
                Label: "Unix to ISO 8601",
                Command:
                    "python developer/TimestampConverter/TimestampConverter.py FromUnix 1798167600"
            },
            {
                Label: "ISO 8601 to Unix",
                Command:
                    "python developer/TimestampConverter/TimestampConverter.py ToUnix 2026-12-25T10:00:00+07:00"
            }
        ],
        Notes: [
            "Values of 100000000000 or more are read as milliseconds.",
            "A date without an offset is treated as local time."
        ]
    }
];

class ArsenalDocumentation {
    constructor() {
        this.ActiveCategory = "all";
        this.ActiveDependency = "all";
        this.SearchQuery = "";
        this.CurrentSectionId = "Overview";
        this.ReducedMotion = window.matchMedia(
            "(prefers-reduced-motion: reduce)"
        ).matches;

        this.CanvasGridLayer = document.getElementById("CanvasGridLayer");
        this.HeroParallaxTarget = document.getElementById("HeroParallaxTarget");
        this.Topbar = document.querySelector(".FloatingTopbar");
        this.ActiveSectionBadge = document.getElementById("ActiveSectionBadge");
        this.ScrollProgressBar = document.getElementById("ScrollProgressBar");
        this.SidebarScrollPct = document.getElementById("SidebarScrollPct");
        this.DockProgressLine = document.getElementById("DockProgressLine");
        this.Sidebar = document.getElementById("FloatingSidebar");
        this.SidebarBackdrop = document.getElementById("SidebarBackdrop");
        this.SidebarToggleBtn = document.getElementById("SidebarToggleBtn");
        this.SidebarCloseBtn = document.getElementById("SidebarCloseBtn");
        this.QuickSearchTrigger = document.getElementById("QuickSearchTrigger");
        this.ToolSearchInput = document.getElementById("ToolSearchInput");
        this.ClearSearchBtn = document.getElementById("ClearSearchBtn");
        this.ToolsGrid = document.getElementById("ToolsGrid");
        this.ResultMeta = document.getElementById("ResultMeta");
        this.EmptyState = document.getElementById("EmptyState");
        this.ResetFiltersBtn = document.getElementById("ResetFiltersBtn");
        this.BackToTopBtn = document.getElementById("BackToTopBtn");
        this.ModalBackdrop = document.getElementById("ToolModalBackdrop");
        this.ModalCloseBtn = document.getElementById("ModalCloseBtn");
        this.ModalCategoryBadge = document.getElementById("ModalCategoryBadge");
        this.ModalToolTitle = document.getElementById("ModalToolTitle");
        this.ModalBody = document.getElementById("ModalBody");
        this.ToastContainer = document.getElementById("ToastContainer");
    }

    Initialize() {
        this.BindSidebarEvents();
        this.BindDomainTiles();
        this.BindTabEvents();
        this.BindFilterEvents();
        this.BindCopyEvents();
        this.BindModalEvents();
        this.BindScrollEvents();
        this.BindRevealObserver();
        this.BindKeyboardShortcuts();
        this.AnimateCounters();
        this.UpdateScrollUi();
        this.RenderTools();
    }

    AnimateCounters() {
        const CounterNodes = document.querySelectorAll("[data-count-target]");
        CounterNodes.forEach(Node => {
            const Target = Number(Node.dataset.countTarget);
            const Pad = Number(Node.dataset.pad || 0);
            if (this.ReducedMotion) {
                Node.textContent = String(Target).padStart(Pad, "0");
                return;
            }
            const Duration = 760;
            const Start = performance.now();
            const Step = Now => {
                const Progress = Math.min((Now - Start) / Duration, 1);
                const Eased = 1 - Math.pow(1 - Progress, 3);
                const Value = Math.round(Target * Eased);
                Node.textContent = String(Value).padStart(Pad, "0");
                if (Progress < 1) {
                    window.requestAnimationFrame(Step);
                }
            };
            window.requestAnimationFrame(Step);
        });
    }

    ToggleSidebar(ShouldOpen) {
        const IsOpen =
            typeof ShouldOpen === "boolean"
                ? ShouldOpen
                : !this.Sidebar.classList.contains("Open");
        this.Sidebar.classList.toggle("Open", IsOpen);
        this.Sidebar.setAttribute("aria-hidden", String(!IsOpen));
        this.SidebarBackdrop.classList.toggle("Visible", IsOpen);
        this.SidebarToggleBtn.setAttribute("aria-expanded", String(IsOpen));
    }

    BindSidebarEvents() {
        this.SidebarToggleBtn.addEventListener("click", () =>
            this.ToggleSidebar()
        );
        this.SidebarCloseBtn.addEventListener("click", () =>
            this.ToggleSidebar(false)
        );
        this.SidebarBackdrop.addEventListener("click", () =>
            this.ToggleSidebar(false)
        );

        document.querySelectorAll(".NavLink").forEach(Link => {
            Link.addEventListener("click", () => {
                document
                    .querySelectorAll(".NavLink")
                    .forEach(Item => Item.classList.remove("Active"));
                Link.classList.add("Active");
                this.ToggleSidebar(false);
            });
        });

        document.querySelectorAll(".NavFilterBtn").forEach(Button => {
            Button.addEventListener("click", () => {
                const TargetCategory = Button.dataset.category;
                this.SetCategory(TargetCategory);
                this.ToggleSidebar(false);
                const CatalogSection = document.getElementById("ToolsCatalog");
                if (CatalogSection) {
                    CatalogSection.scrollIntoView({ behavior: "smooth" });
                }
            });
        });
    }

    BindDomainTiles() {
        document.querySelectorAll("[data-jump-category]").forEach(Tile => {
            Tile.addEventListener("click", () => {
                this.SetCategory(Tile.dataset.jumpCategory);
                const CatalogSection = document.getElementById("ToolsCatalog");
                if (CatalogSection) {
                    CatalogSection.scrollIntoView({ behavior: "smooth" });
                }
            });
        });
    }

    BindTabEvents() {
        document.querySelectorAll(".TabBtn").forEach(Button => {
            Button.addEventListener("click", () => {
                const TargetId = Button.dataset.tab;
                document.querySelectorAll(".TabBtn").forEach(Tab => {
                    Tab.classList.remove("Active");
                    Tab.setAttribute("aria-selected", "false");
                });
                document
                    .querySelectorAll(".TabPanel")
                    .forEach(Panel => Panel.classList.remove("Active"));
                Button.classList.add("Active");
                Button.setAttribute("aria-selected", "true");
                const TargetPanel = document.getElementById(TargetId);
                if (TargetPanel) {
                    TargetPanel.classList.add("Active");
                }
            });
        });
    }

    SetCategory(CategoryKey) {
        this.ActiveCategory = CategoryKey;
        document.querySelectorAll(".ChipBtn").forEach(Chip => {
            const IsActive = Chip.dataset.category === CategoryKey;
            Chip.classList.toggle("Active", IsActive);
            if (IsActive) {
                Chip.scrollIntoView({
                    behavior: "smooth",
                    inline: "nearest",
                    block: "nearest"
                });
            }
        });
        document.querySelectorAll(".NavFilterBtn").forEach(Btn => {
            Btn.classList.toggle(
                "Active",
                Btn.dataset.category === CategoryKey
            );
        });
        this.RenderTools();
    }

    BindFilterEvents() {
        document.querySelectorAll(".ChipBtn").forEach(Chip => {
            Chip.addEventListener("click", () =>
                this.SetCategory(Chip.dataset.category)
            );
        });

        document.querySelectorAll(".DepFilterBtn").forEach(Button => {
            Button.addEventListener("click", () => {
                this.ActiveDependency = Button.dataset.dep;
                document
                    .querySelectorAll(".DepFilterBtn")
                    .forEach(Btn => Btn.classList.remove("Active"));
                Button.classList.add("Active");
                this.RenderTools();
            });
        });

        this.ToolSearchInput.addEventListener("input", Event => {
            this.SearchQuery = Event.target.value.trim().toLowerCase();
            this.ClearSearchBtn.hidden = this.SearchQuery.length === 0;
            this.RenderTools();
        });

        this.ClearSearchBtn.addEventListener("click", () => {
            this.ToolSearchInput.value = "";
            this.SearchQuery = "";
            this.ClearSearchBtn.hidden = true;
            this.ToolSearchInput.focus();
            this.RenderTools();
        });

        this.ResetFiltersBtn.addEventListener("click", () => {
            this.ToolSearchInput.value = "";
            this.SearchQuery = "";
            this.ClearSearchBtn.hidden = true;
            this.ActiveDependency = "all";
            document.querySelectorAll(".DepFilterBtn").forEach(Btn => {
                Btn.classList.toggle("Active", Btn.dataset.dep === "all");
            });
            this.SetCategory("all");
        });

        this.QuickSearchTrigger.addEventListener("click", () => {
            this.FocusSearch();
        });
    }

    FocusSearch() {
        const CatalogSection = document.getElementById("ToolsCatalog");
        if (CatalogSection) {
            CatalogSection.scrollIntoView({ behavior: "smooth" });
        }
        setTimeout(() => {
            this.ToolSearchInput.focus({ preventScroll: true });
        }, 260);
    }

    EscapeHtml(Value) {
        return String(Value)
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;");
    }

    FilterTools() {
        return ToolRegistry.filter(Tool => {
            if (
                this.ActiveCategory !== "all" &&
                Tool.Category !== this.ActiveCategory
            ) {
                return false;
            }
            if (
                this.ActiveDependency !== "all" &&
                Tool.DependencyType !== this.ActiveDependency
            ) {
                return false;
            }
            if (!this.SearchQuery) {
                return true;
            }
            const Haystack = [
                Tool.Name,
                Tool.Category,
                Tool.Description,
                Tool.Requirements,
                ...Tool.Notes,
                ...Tool.Examples.map(Ex => `${Ex.Label} ${Ex.Command}`)
            ]
                .join(" ")
                .toLowerCase();
            return Haystack.includes(this.SearchQuery);
        });
    }

    RenderTools() {
        const Filtered = this.FilterTools();
        this.ResultMeta.textContent = `Showing ${Filtered.length} of ${ToolRegistry.length} tools`;

        if (Filtered.length === 0) {
            this.ToolsGrid.innerHTML = "";
            this.EmptyState.hidden = false;
            return;
        }

        this.EmptyState.hidden = true;
        this.ToolsGrid.innerHTML = Filtered.map((Tool, Index) => {
            const Meta = CategoryMeta[Tool.Category];
            const ReqClass =
                Tool.DependencyType === "external"
                    ? "ReqTag External"
                    : "ReqTag";
            const ReqText =
                Tool.DependencyType === "external" ? "External" : "Stdlib";
            const ScriptPath = `${Tool.Category}/${Tool.Name}/${Tool.Name}.py`;
            const DelayMs = Math.min(Index * 24, 240);

            return `
        <button type="button" class="ToolCard" data-tool="${this.EscapeHtml(Tool.Name)}" style="animation-delay: ${DelayMs}ms">
          <div class="ToolCardTop">
            <span class="CatTag"><i class="fa-solid ${Meta.Icon}" aria-hidden="true"></i> ${Meta.Label}</span>
            <span class="${ReqClass}">${ReqText}</span>
          </div>
          <h3 class="ToolName">${this.EscapeHtml(Tool.Name)}</h3>
          <p class="ToolDesc">${this.EscapeHtml(Tool.Description)}</p>
          <div class="ToolFooter">
            <span class="ToolPath">${this.EscapeHtml(ScriptPath)}</span>
            <span class="ToolActionHint">Inspect <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></span>
          </div>
        </button>
      `;
        }).join("");

        this.ToolsGrid.querySelectorAll(".ToolCard").forEach(Card => {
            Card.addEventListener("click", () => {
                const TargetTool = ToolRegistry.find(
                    Item => Item.Name === Card.dataset.tool
                );
                if (TargetTool) {
                    this.OpenToolModal(TargetTool);
                }
            });
        });
    }

    OpenToolModal(Tool) {
        const Meta = CategoryMeta[Tool.Category];
        const ScriptPath = `${Tool.Category}/${Tool.Name}/${Tool.Name}.py`;
        const QuickLaunch = `python Arsenal.py ${Tool.Name} --help`;

        this.ModalCategoryBadge.innerHTML = `<i class="fa-solid ${Meta.Icon}" aria-hidden="true"></i> ${Meta.Label} Arsenal`;
        this.ModalToolTitle.textContent = Tool.Name;

        const ExamplesHtml = Tool.Examples.map(Example => {
            const SafeCmd = this.EscapeHtml(Example.Command);
            return `
        <div class="ModalExampleItem">
          <div class="ModalExampleHead">
            <span>${this.EscapeHtml(Example.Label)}</span>
            <button type="button" class="CopyBtn" data-copy-raw="${SafeCmd}">
              <i class="fa-regular fa-copy" aria-hidden="true"></i>
              <span>Copy</span>
            </button>
          </div>
          <pre><code>${SafeCmd}</code></pre>
        </div>
      `;
        }).join("");

        const NotesHtml = Tool.Notes.map(
            Note => `<li>${this.EscapeHtml(Note)}</li>`
        ).join("");

        this.ModalBody.innerHTML = `
      <p class="ModalDesc">${this.EscapeHtml(Tool.Description)}</p>
      <div class="ModalMetaBar">
        <span class="RepoBadge"><i class="fa-solid fa-file-code" aria-hidden="true"></i> ${this.EscapeHtml(ScriptPath)}</span>
        <span class="RepoBadge"><i class="fa-solid fa-cube" aria-hidden="true"></i> ${this.EscapeHtml(Tool.Requirements)}</span>
      </div>
      <div>
        <div class="ModalSectionTitle">Quick Launcher</div>
        <div class="ModalExampleItem">
          <div class="ModalExampleHead">
            <span>Show all options</span>
            <button type="button" class="CopyBtn" data-copy-raw="${this.EscapeHtml(QuickLaunch)}">
              <i class="fa-regular fa-copy" aria-hidden="true"></i>
              <span>Copy</span>
            </button>
          </div>
          <pre><code>${this.EscapeHtml(QuickLaunch)}</code></pre>
        </div>
      </div>
      <div>
        <div class="ModalSectionTitle">Usage Examples</div>
        <div class="ModalExampleList">${ExamplesHtml}</div>
      </div>
      <div>
        <div class="ModalSectionTitle">Notes</div>
        <ul class="ModalNotesList">${NotesHtml}</ul>
      </div>
    `;

        this.ModalBody.querySelectorAll(".CopyBtn").forEach(Button => {
            Button.addEventListener("click", () => {
                this.CopyText(Button.dataset.copyRaw, Button);
            });
        });

        this.ModalBackdrop.classList.add("Open");
        this.ModalBackdrop.setAttribute("aria-hidden", "false");
        document.body.style.overflow = "hidden";
        this.ModalCloseBtn.focus({ preventScroll: true });
    }

    CloseToolModal() {
        this.ModalBackdrop.classList.remove("Open");
        this.ModalBackdrop.setAttribute("aria-hidden", "true");
        document.body.style.overflow = "";
    }

    BindModalEvents() {
        this.ModalCloseBtn.addEventListener("click", () =>
            this.CloseToolModal()
        );
        this.ModalBackdrop.addEventListener("click", Event => {
            if (Event.target === this.ModalBackdrop) {
                this.CloseToolModal();
            }
        });
    }

    BindCopyEvents() {
        document.querySelectorAll("[data-copy-target]").forEach(Button => {
            Button.addEventListener("click", () => {
                const TargetEl = document.getElementById(
                    Button.dataset.copyTarget
                );
                if (TargetEl) {
                    this.CopyText(TargetEl.textContent, Button);
                }
            });
        });
    }

    async CopyText(Text, Button) {
        try {
            await navigator.clipboard.writeText(Text);
        } catch {
            const TempArea = document.createElement("textarea");
            TempArea.value = Text;
            TempArea.setAttribute("readonly", "");
            TempArea.style.position = "fixed";
            TempArea.style.opacity = "0";
            document.body.appendChild(TempArea);
            TempArea.select();
            document.execCommand("copy");
            document.body.removeChild(TempArea);
        }

        if (Button) {
            const OriginalHtml = Button.innerHTML;
            const IsInline = Button.classList.contains("InlineCopyBtn");
            Button.classList.add("Copied");
            Button.innerHTML = IsInline
                ? '<i class="fa-solid fa-check" aria-hidden="true"></i>'
                : '<i class="fa-solid fa-check" aria-hidden="true"></i><span>Copied</span>';
            setTimeout(() => {
                Button.classList.remove("Copied");
                Button.innerHTML = OriginalHtml;
            }, 1450);
        }

        this.ShowToast("Command copied to clipboard");
    }

    ShowToast(Message) {
        const Toast = document.createElement("div");
        Toast.className = "ToastItem";
        Toast.innerHTML = `<i class="fa-solid fa-circle-check" aria-hidden="true"></i><span>${this.EscapeHtml(Message)}</span>`;
        this.ToastContainer.appendChild(Toast);
        setTimeout(() => {
            Toast.classList.add("Leaving");
            setTimeout(() => {
                Toast.remove();
            }, 220);
        }, 1800);
    }

    UpdateSectionBadge(SectionId) {
        if (!this.ActiveSectionBadge || this.CurrentSectionId === SectionId) {
            return;
        }
        this.CurrentSectionId = SectionId;
        const NextLabel = SectionLabels[SectionId] || SectionId;
        this.ActiveSectionBadge.classList.add("Swapping");
        setTimeout(() => {
            this.ActiveSectionBadge.textContent = NextLabel;
            this.ActiveSectionBadge.classList.remove("Swapping");
        }, 120);
    }

    UpdateScrollUi() {
        const ScrollTop = window.scrollY;
        const DocHeight =
            document.documentElement.scrollHeight - window.innerHeight;
        const Ratio =
            DocHeight > 0 ? Math.min(Math.max(ScrollTop / DocHeight, 0), 1) : 0;
        const Percent = Math.round(Ratio * 100);

        if (this.ScrollProgressBar) {
            this.ScrollProgressBar.style.transform = `scaleX(${Ratio})`;
        }
        if (this.DockProgressLine) {
            this.DockProgressLine.style.transform = `scaleX(${Ratio})`;
        }
        if (this.SidebarScrollPct) {
            this.SidebarScrollPct.textContent = `${Percent}%`;
        }
        if (this.Topbar) {
            this.Topbar.classList.toggle("Scrolled", ScrollTop > 16);
        }
        if (!this.ReducedMotion) {
            if (this.CanvasGridLayer) {
                const GridShift = Math.min(ScrollTop * 0.08, 40);
                this.CanvasGridLayer.style.transform = `translate3d(0, ${-GridShift}px, 0)`;
            }
            if (this.HeroParallaxTarget && ScrollTop < 640) {
                const HeroShift = ScrollTop * 0.1;
                const HeroOpacity = Math.max(1 - ScrollTop / 580, 0.3);
                this.HeroParallaxTarget.style.transform = `translate3d(0, ${HeroShift}px, 0)`;
                this.HeroParallaxTarget.style.opacity = `${HeroOpacity}`;
            }
        }

        const ShowBackToTop = ScrollTop > 280;
        this.BackToTopBtn.classList.toggle("Visible", ShowBackToTop);
        this.BackToTopBtn.setAttribute("aria-hidden", String(!ShowBackToTop));
    }

    BindScrollEvents() {
        let TickPending = false;
        window.addEventListener(
            "scroll",
            () => {
                if (!TickPending) {
                    TickPending = true;
                    window.requestAnimationFrame(() => {
                        this.UpdateScrollUi();
                        TickPending = false;
                    });
                }
            },
            { passive: true }
        );

        this.BackToTopBtn.addEventListener("click", () => {
            window.scrollTo({ top: 0, behavior: "smooth" });
        });

        const Sections = document.querySelectorAll("main section[id]");
        const NavObserver = new IntersectionObserver(
            Entries => {
                Entries.forEach(Entry => {
                    if (Entry.isIntersecting) {
                        const SectionId = Entry.target.getAttribute("id");
                        document.querySelectorAll(".NavLink").forEach(Link => {
                            Link.classList.toggle(
                                "Active",
                                Link.dataset.section === SectionId
                            );
                        });
                        this.UpdateSectionBadge(SectionId);
                    }
                });
            },
            { rootMargin: "-20% 0px -65% 0px" }
        );

        Sections.forEach(Section => NavObserver.observe(Section));
    }

    BindRevealObserver() {
        const Blocks = document.querySelectorAll(".RevealBlock");
        if (!("IntersectionObserver" in window) || this.ReducedMotion) {
            Blocks.forEach(El => El.classList.add("InView"));
            return;
        }

        const RevealObserver = new IntersectionObserver(
            (Entries, Observer) => {
                Entries.forEach(Entry => {
                    if (Entry.isIntersecting) {
                        Entry.target.classList.add("InView");
                        Observer.unobserve(Entry.target);
                    }
                });
            },
            { threshold: 0.06, rootMargin: "0px 0px -48px 0px" }
        );

        Blocks.forEach(El => RevealObserver.observe(El));
    }

    BindKeyboardShortcuts() {
        document.addEventListener("keydown", Event => {
            if (
                (Event.ctrlKey || Event.metaKey) &&
                Event.key.toLowerCase() === "k"
            ) {
                Event.preventDefault();
                this.FocusSearch();
            } else if (Event.key === "Escape") {
                if (this.ModalBackdrop.classList.contains("Open")) {
                    this.CloseToolModal();
                } else if (this.Sidebar.classList.contains("Open")) {
                    this.ToggleSidebar(false);
                }
            }
        });
    }
}

document.addEventListener("DOMContentLoaded", () => {
    const App = new ArsenalDocumentation();
    App.Initialize();
});
