#!/usr/bin/env python3
"""
NOXORA TOOLS : WSH.LITE V1.12.0
Termux Non-Root Wi-Fi Security & Network Diagnostics Tool
Theme: Ubuntu (Orange, White, Red)
Languages: Indonesia (id), English (en), Japanese (ja), Chinese (zh)
"""

import json
import os
import shutil
import subprocess
import sys
import urllib.error
import urllib.request

# ==========================================
# UBUNTU THEME COLORS (ANSI)
# ==========================================
ORANGE = "\033[38;5;208m"
RED = "\033[91m"
WHITE = "\033[97m"
GRAY = "\033[90m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BOLD = "\033[1m"
RESET = "\033[0m"

# ==========================================
# OPENCODE API CONFIGURATION
# ==========================================
OPENCODE_API_URL = os.environ.get("OPENCODE_API_URL", "https://api.opencode.ai/v1/chat/completions")
OPENCODE_API_KEY = os.environ.get("OPENCODE_API_KEY", "")
OPENCODE_MODEL = os.environ.get("OPENCODE_MODEL", "gpt-4o-mini")

CURRENT_LANG = "id"

LANG_TEXTS = {
    "id": {
        "mode": "Mode      : Termux Non-Root (Akses Pengembang)",
        "select_menu": "Pilih Menu:",
        "m1": "Melihat Koneksi Wi-Fi Tersedia (SSID)",
        "m2": "Scan WPA2/PSK Wi-Fi (Audit Kerentanan Pasif)",
        "m3": "OpenCode API (Analisis AI Jalur Wi-Fi)",
        "m4": "Memantau Koneksi & Gateway (Non-Root / Admin Router)",
        "m5": "Mode Wifite / Monitor Mode (Perlu ROOT & Adapter)",
        "m6": "Ganti Bahasa (ID / EN / JA / ZH)",
        "m0": "Keluar",
        "scanning": "[*] Memindai jaringan Wi-Fi di sekitar...",
        "no_termux_api": "[!] 'termux-wifi-scaninfo' tidak ditemukan. Install: pkg install termux-api",
        "scan_fail": "[!] Gagal menjalankan termux-wifi-scaninfo.",
        "scan_timeout": "[!] Timeout saat memindai Wi-Fi. Pastikan Lokasi/GPS HP aktif.",
        "invalid_json": "[!] Output termux-wifi-scaninfo tidak valid.",
        "h1": "--- [1] DAFTAR KONEKSI WI-FI TERSEDIA (SSID) ---",
        "h2": "--- [2] AUDIT KERENTANAN WI-FI (WPA2/PSK & ENKRIPSI) ---",
        "h3": "--- [3] OPENCODE AI : ANALISIS JALUR WI-FI ---",
        "h4": "--- [4] MONITOR KONEKSI & LALU LINTAS WI-FI (NON-ROOT) ---",
        "h5": "--- [5] CEK AKSES ROOT & ADAPTER WI-FI (WIFITE) ---",
        "wifite_warn": "[PERINGATAN] Akses ROOT atau Adapter Wi-Fi Monitor Mode tidak terdeteksi!",
        "wifite_adv": "[HIMBAUAN] Fitur ini membutuhkan HP yang sudah di-ROOT dan Adapter Wi-Fi eksternal (OTG) yang mendukung Monitor Mode. Gunakan Menu [1]-[4] untuk mode Non-Root yang aman.",
        "wifite_ready": "[INFO] Akses ROOT & tools terdeteksi. Pastikan Anda hanya mengaudit jaringan milik sendiri.",
        "ask_key": "Masukkan OpenCode API Key (atau set env OPENCODE_API_KEY): ",
        "key_empty": "[!] API Key kosong. Dibatalkan.",
        "ask_target": "Masukkan SSID / info jaringan yang ingin dianalisis: ",
        "input_empty": "[!] Input kosong.",
        "contacting_ai": "[*] Menghubungi OpenCode AI...",
        "ai_result": "[Hasil Analisis OpenCode AI]",
        "non_root_info": "[Info] Mode Non-Root tidak dapat melakukan raw packet sniffing (Wireshark).",
        "ask_gw": "Masukkan IP Gateway / Router Admin (default 192.168.1.1): ",
        "pinging": "[*] Menguji latensi ke",
        "bye": "Terima kasih telah menggunakan NOXORA TOOLS : WSH.LITE V1.12.0",
        "invalid_choice": "[!] Pilihan tidak valid.",
        "press_enter": "Tekan [Enter] untuk kembali ke menu...",
    },
    "en": {
        "mode": "Mode      : Termux Non-Root (Developer Access)",
        "select_menu": "Select Menu:",
        "m1": "View Available Wi-Fi Connections (SSID)",
        "m2": "Scan WPA2/PSK Wi-Fi (Passive Vulnerability Audit)",
        "m3": "OpenCode API (AI Wi-Fi Path Security Analysis)",
        "m4": "Monitor Connection & Gateway (Non-Root / Router Admin)",
        "m5": "Wifite / Monitor Mode (Requires ROOT & Adapter)",
        "m6": "Change Language (ID / EN / JA / ZH)",
        "m0": "Exit",
        "scanning": "[*] Scanning nearby Wi-Fi networks...",
        "no_termux_api": "[!] 'termux-wifi-scaninfo' not found. Install: pkg install termux-api",
        "scan_fail": "[!] Failed to run termux-wifi-scaninfo.",
        "scan_timeout": "[!] Wi-Fi scan timed out. Ensure Location/GPS is enabled.",
        "invalid_json": "[!] Invalid output from termux-wifi-scaninfo.",
        "h1": "--- [1] AVAILABLE WI-FI CONNECTIONS (SSID) ---",
        "h2": "--- [2] WI-FI VULNERABILITY AUDIT (WPA2/PSK & ENCRYPTION) ---",
        "h3": "--- [3] OPENCODE AI : WI-FI PATH ANALYSIS ---",
        "h4": "--- [4] WI-FI CONNECTION & GATEWAY MONITOR (NON-ROOT) ---",
        "h5": "--- [5] ROOT ACCESS & WI-FI ADAPTER CHECK (WIFITE) ---",
        "wifite_warn": "[WARNING] ROOT access or Monitor-Mode Wi-Fi Adapter not detected!",
        "wifite_adv": "[ADVISORY] This feature requires a ROOTED device and an external OTG Wi-Fi adapter supporting Monitor Mode. Please use Menu [1]-[4] for safe Non-Root mode.",
        "wifite_ready": "[INFO] ROOT access & tools detected. Only audit networks you own or have permission for.",
        "ask_key": "Enter OpenCode API Key (or set env OPENCODE_API_KEY): ",
        "key_empty": "[!] API Key is empty. Cancelled.",
        "ask_target": "Enter SSID / network info to analyze: ",
        "input_empty": "[!] Input is empty.",
        "contacting_ai": "[*] Contacting OpenCode AI...",
        "ai_result": "[OpenCode AI Analysis Result]",
        "non_root_info": "[Info] Non-Root mode cannot perform raw packet sniffing (Wireshark).",
        "ask_gw": "Enter Gateway / Router Admin IP (default 192.168.1.1): ",
        "pinging": "[*] Testing latency to",
        "bye": "Thank you for using NOXORA TOOLS : WSH.LITE V1.12.0",
        "invalid_choice": "[!] Invalid choice.",
        "press_enter": "Press [Enter] to return to menu...",
    },
    "ja": {
        "mode": "モード    : Termux 非Root (開発者アクセス)",
        "select_menu": "メニューを選択:",
        "m1": "利用可能なWi-Fi接続を表示 (SSID)",
        "m2": "WPA2/PSK Wi-Fi スキャン (パッシブ脆弱性診断)",
        "m3": "OpenCode API (AIによるWi-Fi経路の安全性分析)",
        "m4": "接続・ゲートウェイ監視 (非Root / ルーター管理)",
        "m5": "Wifite / モニターモード (ROOT & アダプター必須)",
        "m6": "言語変更 (ID / EN / JA / ZH)",
        "m0": "終了",
        "scanning": "[*] 周辺のWi-Fiネットワークをスキャン中...",
        "no_termux_api": "[!] 'termux-wifi-scaninfo' が見つかりません。Install: pkg install termux-api",
        "scan_fail": "[!] termux-wifi-scaninfo の実行に失敗しました。",
        "scan_timeout": "[!] タイムアウトしました。位置情報(GPS)がオンか確認してください。",
        "invalid_json": "[!] termux-wifi-scaninfo の出力が無効です。",
        "h1": "--- [1] 利用可能なWI-FI接続一覧 (SSID) ---",
        "h2": "--- [2] WI-FI 脆弱性診断 (WPA2/PSK & 暗号化) ---",
        "h3": "--- [3] OPENCODE AI : WI-FI 経路分析 ---",
        "h4": "--- [4] WI-FI 接続・ゲートウェイ監視 (非ROOT) ---",
        "h5": "--- [5] ROOT権限 & WI-FIアダプター確認 (WIFITE) ---",
        "wifite_warn": "[警告] ROOT権限またはモニターモード対応Wi-Fiアダプターが検出されませんでした！",
        "wifite_adv": "[推奨] この機能にはROOT化端末とモニターモード対応の外付けOTG Wi-Fiアダプターが必要です。安全な非ROOTモードにはメニュー [1]〜[4] をご利用ください。",
        "wifite_ready": "[情報] ROOT権限とツールが検出されました。所有するネットワークのみ診断してください。",
        "ask_key": "OpenCode APIキーを入力してください (または環境変数 OPENCODE_API_KEY): ",
        "key_empty": "[!] APIキーが空です。キャンセルしました。",
        "ask_target": "分析するSSIDまたはネットワーク情報を入力: ",
        "input_empty": "[!] 入力が空です。",
        "contacting_ai": "[*] OpenCode AI に接続中...",
        "ai_result": "[OpenCode AI 分析結果]",
        "non_root_info": "[情報] 非Rootモードでは生パケットキャプチャ(Wireshark)は利用できません。",
        "ask_gw": "ゲートウェイ / ルーターIPを入力 (デフォルト 192.168.1.1): ",
        "pinging": "[*] レイテンシをテスト中:",
        "bye": "NOXORA TOOLS : WSH.LITE V1.12.0 をご利用いただきありがとうございました",
        "invalid_choice": "[!] 無効な選択です。",
        "press_enter": "[Enter] キーを押してメニューに戻る...",
    },
    "zh": {
        "mode": "模式      : Termux 免Root (开发者权限)",
        "select_menu": "选择菜单:",
        "m1": "查看可用 Wi-Fi 连接 (SSID)",
        "m2": "扫描 WPA2/PSK Wi-Fi (被动漏洞审计)",
        "m3": "OpenCode API (AI 分析 Wi-Fi 路径安全性)",
        "m4": "监控连接与网关 (免Root / 路由器管理)",
        "m5": "Wifite / 监听模式 (需要 ROOT 与外接网卡)",
        "m6": "切换语言 (ID / EN / JA / ZH)",
        "m0": "退出",
        "scanning": "[*] 正在扫描附近的 Wi-Fi 网络...",
        "no_termux_api": "[!] 未找到 'termux-wifi-scaninfo'。请安装: pkg install termux-api",
        "scan_fail": "[!] 运行 termux-wifi-scaninfo 失败。",
        "scan_timeout": "[!] 扫描超时。请确保手机定位/GPS已开启。",
        "invalid_json": "[!] termux-wifi-scaninfo 输出无效。",
        "h1": "--- [1] 可用 WI-FI 连接列表 (SSID) ---",
        "h2": "--- [2] WI-FI 漏洞审计 (WPA2/PSK & 加密) ---",
        "h3": "--- [3] OPENCODE AI : WI-FI 路径分析 ---",
        "h4": "--- [4] WI-FI 连接与网关监控 (免ROOT) ---",
        "h5": "--- [5] ROOT 权限与 WI-FI 网卡检测 (WIFITE) ---",
        "wifite_warn": "[警告] 未检测到 ROOT 权限或支持监听模式的 Wi-Fi 网卡！",
        "wifite_adv": "[建议] 此功能需要已获取 ROOT 权限的设备及支持监听模式的外接 OTG 网卡。请使用菜单 [1]-[4] 进行安全的免 ROOT 检测。",
        "wifite_ready": "[提示] 已检测到 ROOT 权限与工具，请仅对您拥有授权的网络进行审计。",
        "ask_key": "请输入 OpenCode API Key (或设置环境变量 OPENCODE_API_KEY): ",
        "key_empty": "[!] API Key 为空，已取消。",
        "ask_target": "请输入要分析的 SSID 或网络信息: ",
        "input_empty": "[!] 输入为空。",
        "contacting_ai": "[*] 正在连接 OpenCode AI...",
        "ai_result": "[OpenCode AI 分析结果]",
        "non_root_info": "[提示] 免Root模式无法进行原始数据包抓包 (Wireshark)。",
        "ask_gw": "输入网关 / 路由器管理 IP (默认 192.168.1.1): ",
        "pinging": "[*] 正在测试延迟:",
        "bye": "感谢使用 NOXORA TOOLS : WSH.LITE V1.12.0",
        "invalid_choice": "[!] 无效选项。",
        "press_enter": "按 [Enter] 返回菜单...",
    },
}


def t(key: str) -> str:
    return LANG_TEXTS.get(CURRENT_LANG, LANG_TEXTS["id"]).get(key, key)


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def print_banner():
    clear_screen()
    print(f"{ORANGE}{BOLD}============================================================{RESET}")
    print(f"{RED}{BOLD}   _  _  ___ __  __ ___  ___   _     _____ ___   ___  _    {RESET}")
    print(f"{ORANGE}{BOLD}  | \\| |/ _ \\\\ \\/ // _ \\| _ \\ /_\\   |_   _/ _ \\ / _ \\| |   {RESET}")
    print(f"{WHITE}{BOLD}  | .` | (_) |>  <| (_) |   // _ \\    | || (_) | (_) | |__ {RESET}")
    print(f"{RED}{BOLD}  |_|\\_|\\___//_/\\_\\\\___/|_|_/_/ \\_\\   |_| \\___/ \\___/|____|{RESET}")
    print(f"{ORANGE}{BOLD}============================================================{RESET}")
    print(f"{WHITE}{BOLD}  Developer : {ORANGE}NOXORA TOOLS : WSH.LITE V1.12.0{RESET}")
    print(f"{GREEN}  {t('mode')}{RESET}")
    print(f"{ORANGE}{BOLD}============================================================{RESET}\n")


def select_language():
    global CURRENT_LANG
    print_banner()
    print(f"{WHITE}{BOLD}Select Language / Pilih Bahasa / 言語選択 / 选择语言:{RESET}")
    print(f"  {ORANGE}[1]{WHITE} Indonesia")
    print(f"  {ORANGE}[2]{WHITE} English")
    print(f"  {ORANGE}[3]{WHITE} 日本語 (Japanese)")
    print(f"  {ORANGE}[4]{WHITE} 中文 (Chinese)\n")
    choice = input(f"{ORANGE}{BOLD}LANG > {RESET}").strip()
    mapping = {"1": "id", "2": "en", "3": "ja", "4": "zh"}
    if choice in mapping:
        CURRENT_LANG = mapping[choice]


def get_wifi_scan():
    if shutil.which("termux-wifi-scaninfo") is None:
        print(f"{RED}{t('no_termux_api')}{RESET}\n")
        return None
    try:
        print(f"{ORANGE}{t('scanning')}{RESET}")
        result = subprocess.run(["termux-wifi-scaninfo"], capture_output=True, text=True, timeout=15)
        if result.returncode != 0:
            print(f"{RED}{t('scan_fail')}{RESET}")
            return None
        return json.loads(result.stdout)
    except subprocess.TimeoutExpired:
        print(f"{RED}{t('scan_timeout')}{RESET}")
        return None
    except json.JSONDecodeError:
        print(f"{RED}{t('invalid_json')}{RESET}")
        return None


def menu_1_list_ssid():
    print(f"\n{ORANGE}{BOLD}{t('h1')}{RESET}\n")
    networks = get_wifi_scan()
    if not networks:
        return
    print(f"{WHITE}{BOLD}{'SSID':<28} {'BSSID':<19} {'RSSI':<8} {'FREQ':<8} {'SECURITY'}{RESET}")
    print(f"{GRAY}{'-' * 80}{RESET}")
    for net in networks:
        ssid = net.get("ssid") or "<Hidden SSID>"
        bssid = net.get("bssid", "-")
        rssi = f"{net.get('rssi', '-')} dBm"
        freq = f"{net.get('frequency_mhz', '-')} MHz"
        caps = net.get("capabilities", "-")
        print(f"{WHITE}{ssid[:27]:<28} {GRAY}{bssid:<19} {ORANGE}{rssi:<8} {WHITE}{freq:<8} {RED}{caps}{RESET}")
    print()


def evaluate_security(capabilities: str):
    caps = capabilities.upper()
    if "WEP" in caps:
        return "CRITICAL (WEP)", RED
    if "WPA3" in caps or "SAE" in caps:
        return "SAFE (WPA3)", GREEN
    if "WPA2" in caps and "PSK" in caps:
        if "TKIP" in caps and "CCMP" not in caps:
            return "VULNERABLE (WPA2-TKIP)", YELLOW
        return "SECURE (WPA2-PSK)", GREEN
    if "WPA" in caps and "PSK" in caps:
        return "WEAK (WPA1)", YELLOW
    if "ESS" in caps and "WPA" not in caps and "WEP" not in caps:
        return "UNSAFE (OPEN)", RED
    return "UNKNOWN", GRAY


def menu_2_scan_wpa2():
    print(f"\n{ORANGE}{BOLD}{t('h2')}{RESET}\n")
    networks = get_wifi_scan()
    if not networks:
        return
    for net in networks:
        ssid = net.get("ssid") or "<Hidden SSID>"
        caps = net.get("capabilities", "")
        status, color = evaluate_security(caps)
        wps_flag = f"{YELLOW}[WPS]{RESET}" if "WPS" in caps.upper() else ""
        print(f"{WHITE}{BOLD}SSID   : {ORANGE}{ssid}{RESET} {wps_flag}")
        print(f"{WHITE}Status : {color}{BOLD}{status}{RESET}")
        print(f"{GRAY}{'-' * 50}{RESET}")
    print()


def menu_3_opencode_api():
    print(f"\n{ORANGE}{BOLD}{t('h3')}{RESET}\n")
    api_key = OPENCODE_API_KEY or input(f"{WHITE}{t('ask_key')}{ORANGE}").strip()
    print(RESET, end="")
    if not api_key:
        print(f"{RED}{t('key_empty')}{RESET}\n")
        return

    target_info = input(f"{WHITE}{t('ask_target')}{ORANGE}").strip()
    print(RESET, end="")
    if not target_info:
        print(f"{RED}{t('input_empty')}{RESET}\n")
        return

    payload = {
        "model": OPENCODE_MODEL,
        "messages": [
            {
                "role": "system",
                "content": "You are a defensive network security assistant. Analyze the Wi-Fi info and assess if the path is safe or risky, replying in the user's language.",
            },
            {"role": "user", "content": f"Analyze Wi-Fi security: {target_info}"},
        ],
        "temperature": 0.3,
    }

    req = urllib.request.Request(
        OPENCODE_API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"},
        method="POST",
    )

    print(f"{ORANGE}{t('contacting_ai')}{RESET}")
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            body = json.loads(resp.read().decode("utf-8"))
            answer = body["choices"][0]["message"]["content"]
            print(f"\n{GREEN}{BOLD}{t('ai_result')}{RESET}")
            print(f"{WHITE}{answer}{RESET}\n")
    except Exception as e:
        print(f"{RED}[!] Error: {e}{RESET}\n")


def menu_4_traffic_monitor():
    print(f"\n{ORANGE}{BOLD}{t('h4')}{RESET}\n")
    print(f"{GRAY}{t('non_root_info')}{RESET}\n")

    if shutil.which("termux-wifi-connectioninfo"):
        try:
            res = subprocess.run(["termux-wifi-connectioninfo"], capture_output=True, text=True, timeout=10)
            if res.returncode == 0:
                info = json.loads(res.stdout)
                print(f"{WHITE}SSID   : {ORANGE}{info.get('ssid', '-')}{RESET}")
                print(f"{WHITE}IP     : {WHITE}{info.get('ip', '-')}{RESET}")
                print(f"{WHITE}Speed  : {GREEN}{info.get('link_speed_mbps', '-')} Mbps{RESET}\n")
        except Exception as e:
            print(f"{RED}[!] Error: {e}{RESET}\n")

    gateway = input(f"{WHITE}{t('ask_gw')}{ORANGE}").strip() or "192.168.1.1"
    print(RESET, end="")
    print(f"{ORANGE}{t('pinging')} {gateway}...{RESET}")
    subprocess.run(["ping", "-n" if os.name == "nt" else "-c", "4", gateway])
    print()


def menu_5_wifite_check():
    print(f"\n{ORANGE}{BOLD}{t('h5')}{RESET}\n")
    is_root = hasattr(os, "geteuid") and os.geteuid() == 0
    has_wifite = shutil.which("wifite") is not None
    has_iwconfig = shutil.which("iwconfig") is not None

    if not is_root or not (has_wifite and has_iwconfig):
        print(f"{RED}{BOLD}{t('wifite_warn')}{RESET}")
        print(f"{YELLOW}{t('wifite_adv')}{RESET}\n")
        return

    print(f"{GREEN}{t('wifite_ready')}{RESET}\n")


def main():
    select_language()
    while True:
        print_banner()
        print(f"{WHITE}{BOLD}{t('select_menu')}{RESET}")
        print(f"  {ORANGE}[1]{WHITE} {t('m1')}")
        print(f"  {ORANGE}[2]{WHITE} {t('m2')}")
        print(f"  {ORANGE}[3]{WHITE} {t('m3')}")
        print(f"  {ORANGE}[4]{WHITE} {t('m4')}")
        print(f"  {ORANGE}[5]{WHITE} {t('m5')}")
        print(f"  {ORANGE}[6]{WHITE} {t('m6')}")
        print(f"  {RED}[0]{WHITE} {t('m0')}\n")

        choice = input(f"{ORANGE}{BOLD}NOXORA > {RESET}").strip()
        if choice == "1":
            menu_1_list_ssid()
        elif choice == "2":
            menu_2_scan_wpa2()
        elif choice == "3":
            menu_3_opencode_api()
        elif choice == "4":
            menu_4_traffic_monitor()
        elif choice == "5":
            menu_5_wifite_check()
        elif choice == "6":
            select_language()
            continue
        elif choice == "0":
            print(f"\n{ORANGE}{t('bye')}{RESET}")
            sys.exit(0)
        else:
            print(f"\n{RED}{t('invalid_choice')}{RESET}")

        input(f"{GRAY}{t('press_enter')}{RESET}")


if __name__ == "__main__":
    main()
