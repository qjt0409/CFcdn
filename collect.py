#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, re, sys, os, ipaddress
from collections import Counter, defaultdict
from datetime import datetime, timezone, timedelta
from urllib.request import Request, urlopen

UA = {"User-Agent": "Mozilla/5.0 (compatible; BestCF-Aggregator/1.0)"}
TIMEOUT = 15
BJ = timezone(timedelta(hours=8))
BESTCF_RAW = "https://raw.githubusercontent.com/free-nodes/bestcf/main"

SOURCES = [
    ("BestCFip-v4", "https://raw.githubusercontent.com/joname1/BestCFip/main/ipv4.txt", "ip"),
    ("BestCFip-v6", "https://raw.githubusercontent.com/joname1/BestCFip/main/ipv6.txt", "ip"),
    ("Uouin", "https://api.uouin.com/cloudflare.html", "ip"),
    ("ZXW-164746", "https://ip.164746.xyz", "ip"),
    ("HaoGeGe", "https://ip.haogege.xyz", "ip"),
    ("VPS789-API", "https://vps789.com/openApi/cfIpApi", "ip"),
    ("WeTest-v4", "https://www.wetest.vip/page/cloudflare/address_v4.html", "ip"),
    ("WeTest-v6", "https://www.wetest.vip/page/cloudflare/address_v6.html", "ip"),
    ("CFYes-web", "https://cf.090227.xyz/CloudFlareYes", "ip"),
    ("CMLiusss-ct", "https://addressesapi.090227.xyz/ct", "ip"),
    ("CMLiusss-cmcc-v6", "https://addressesapi.090227.xyz/cmcc-ipv6", "ip"),
    ("FaaS-CN", "https://raw.githubusercontent.com/xingpingcn/enhanced-FaaS-in-China/main/Cf.json", "ip"),
    ("IPDB-bestcfv4", "https://raw.githubusercontent.com/ymyuuu/IPDB/main/BestCF/bestcfv4.txt", "ip"),
    ("IPDB-bestcfv6", "https://raw.githubusercontent.com/ymyuuu/IPDB/main/BestCF/bestcfv6.txt", "ip"),
    ("IPDB-bestcf-api", "https://ipdb.api.030101.xyz/?type=bestcf&country=true", "ip"),
    ("IPDB-bestproxy-api", "https://ipdb.api.030101.xyz/?type=bestproxy&country=true", "proxy"),
    ("CFST-cidr4", "https://raw.githubusercontent.com/XIU2/CloudflareSpeedTest/master/ip.txt", "cidr4"),
    ("CFST-cidr6", "https://raw.githubusercontent.com/XIU2/CloudflareSpeedTest/master/ipv6.txt", "cidr6"),
    ("bestcf-cfyes-v4", BESTCF_RAW + "/cfyes/ipv4.txt", "ip"),
    ("bestcf-cfyes-v6", BESTCF_RAW + "/cfyes/ipv6.txt", "ip"),
    ("bestcf-cmliu", BESTCF_RAW + "/cmliu/all.txt", "ip"),
    ("bestcf-cmliu2", BESTCF_RAW + "/cmliu2/all.txt", "ip"),
    ("bestcf-lajiao", BESTCF_RAW + "/lajiao/all.txt", "ip"),
    ("bestcf-lzj", BESTCF_RAW + "/lzj/all.txt", "ip"),
    ("bestcf-luoli", BESTCF_RAW + "/luoli/all.txt", "ip"),
    ("bestcf-moistr", BESTCF_RAW + "/moistr/all.txt", "ip"),
    ("bestcf-kristi", BESTCF_RAW + "/kristi/all.txt", "ip"),
    ("bestcf-uouin", BESTCF_RAW + "/uouin/all.txt", "ip"),
    ("bestcf-yutian", BESTCF_RAW + "/yutian/all.txt", "ip"),
    ("bestcf-ircf", BESTCF_RAW + "/ircf/ipv4.txt", "ip"),
    ("bestcf-nirevil-v4", BESTCF_RAW + "/nirevil/ipv4.txt", "ip"),
    ("bestcf-nirevil-v6", BESTCF_RAW + "/nirevil/ipv6.txt", "ip"),
    ("bestcf-vvhan-v4", BESTCF_RAW + "/vvhan/ipv4.txt", "ip"),
    ("bestcf-vvhan-v6", BESTCF_RAW + "/vvhan/ipv6.txt", "ip"),
    ("bestcf-wetest", BESTCF_RAW + "/wetest/ipv4.txt", "ip"),
    ("bestcf-xinyitang3", BESTCF_RAW + "/xinyitang3/ipv4.txt", "ip"),
    ("bestcf-zhixuan", BESTCF_RAW + "/zhixuanwang/ipv4-onlyip.txt", "ip"),
    ("bestcf-entryip", BESTCF_RAW + "/entryip/50.txt", "ip"),
    ("bestcf-vps789-top100", BESTCF_RAW + "/vps789/top100.txt", "ip"),
    ("bestcf-gslege", BESTCF_RAW + "/gslege/Cfxyz.txt", "ip"),
    ("bestcf-gslege-US@US", BESTCF_RAW + "/gslege/US.txt", "ip"),
    ("bestcf-gslege-SG@SG", BESTCF_RAW + "/gslege/SG.txt", "ip"),
    ("bestcf-gslege-JP@JP", BESTCF_RAW + "/gslege/JP.txt", "ip"),
    ("bestcf-gslege-DE@DE", BESTCF_RAW + "/gslege/DE.txt", "ip"),
    ("bestcf-gslege-NL@NL", BESTCF_RAW + "/gslege/NL.txt", "ip"),
    ("bestcf-s5gy", BESTCF_RAW + "/s5gy/all.txt", "ip"),
    ("bestcf-s5gy-HK@HK", BESTCF_RAW + "/s5gy/hk.txt", "ip"),
    ("bestcf-s5gy-SG@SG", BESTCF_RAW + "/s5gy/sg.txt", "ip"),
    ("bestcf-s5gy-JP@JP", BESTCF_RAW + "/s5gy/jp.txt", "ip"),
    ("bestcf-s5gy-KR@KR", BESTCF_RAW + "/s5gy/kr.txt", "ip"),
    ("bestcf-s5gy-TW@TW", BESTCF_RAW + "/s5gy/tw.txt", "ip"),
    ("bestcf-s5gy-US@US", BESTCF_RAW + "/s5gy/us.txt", "ip"),
    ("bestcf-tiancheng", BESTCF_RAW + "/tiancheng/all.txt", "ip"),
    ("bestcf-tiancheng-HK@HK", BESTCF_RAW + "/tiancheng/hk.txt", "ip"),
    ("bestcf-tiancheng-SG@SG", BESTCF_RAW + "/tiancheng/sg.txt", "ip"),
    ("bestcf-tiancheng-JP@JP", BESTCF_RAW + "/tiancheng/jp.txt", "ip"),
    ("bestcf-tiancheng-KR@KR", BESTCF_RAW + "/tiancheng/kr.txt", "ip"),
    ("bestcf-tiancheng-TW@TW", BESTCF_RAW + "/tiancheng/tw.txt", "ip"),
    ("bestcf-tiancheng-US@US", BESTCF_RAW + "/tiancheng/us.txt", "ip"),
    ("bestcf-tiancheng2", BESTCF_RAW + "/tiancheng2/all.txt", "ip"),
    ("bestcf-tiancheng3", BESTCF_RAW + "/tiancheng3/all.txt", "ip"),
    ("MJZ-unicom", "https://cf.junzhen.qzz.io/best_ips.txt", "ip"),
    ("MJZ-telecom", "https://cf.junzhen.qzz.io/best_ips_bj.txt", "ip"),
    ("SS-mobile", "https://raw.githubusercontent.com/svip-s/cloudflare_ip/main/best_ips.txt", "ip"),
    ("LZ-telecom", "https://raw.githubusercontent.com/love-ztm/cfip/main/best_ips.txt", "ip"),
    ("LZ-unicom", "https://raw.githubusercontent.com/love-ztm/cfip/main/ubest_ips.txt", "ip"),
    ("Yuanxiawan", "https://raw.githubusercontent.com/yuanxiawan/cfipv4db/main/cfip.txt", "ip"),
    ("CM3-addressesapi", "https://raw.githubusercontent.com/cmliu/WorkerVless2sub/main/addressesapi.txt", "ip"),
    ("LancelotRar", "https://raw.githubusercontent.com/LancelotRar/best-cf-ips/main/best-cf-ip-scanned-top100.txt", "ip"),
    ("JieChaoCC", "https://raw.githubusercontent.com/JieChaoCC/cf-ip-auto/main/data/ipapi.txt", "ip"),
    ("Ahang", "https://raw.githubusercontent.com/ahang39/router/main/all.txt", "ip"),
    ("Einsitang", "https://raw.githubusercontent.com/einsitang/my-fast-cf-ip/master/fastips.txt", "ip"),
    ("Hubbylei", "https://raw.githubusercontent.com/hubbylei/bestcf/main/bestcf.txt", "ip"),
    ("Tiancheng4-wetest", "https://raw.githubusercontent.com/gshtwy/CF-DNS-Clone/main/wetest-cloudflare-v4.txt", "ip"),
    ("IPDB-root-bestcf", "https://raw.githubusercontent.com/ymyuuu/IPDB/main/bestcf.txt", "ip"),
    ("IPDB-csv-v4", "https://raw.githubusercontent.com/ymyuuu/IPDB/main/BestCF/ipv4.csv", "ip"),
    ("IPDB-csv-v6", "https://raw.githubusercontent.com/ymyuuu/IPDB/main/BestCF/ipv6.csv", "ip"),
    ("IPDB-cfv4-api", "https://ipdb.api.030101.xyz/?type=cfv4&country=true", "cfull"),
    ("IPDB-cfv6-api", "https://ipdb.api.030101.xyz/?type=cfv6&country=true", "cidr6"),
    ("IPDB-ali", "https://raw.githubusercontent.com/ymyuuu/IPDB/main/BestAli/bestaliv4.txt", "ali"),
    ("IPDB-ali-csv", "https://raw.githubusercontent.com/ymyuuu/IPDB/main/BestAli/aliv4.csv", "ali"),
    ("IPDB-edg", "https://raw.githubusercontent.com/ymyuuu/IPDB/main/BestEDG/bestedgv4.txt", "edg"),
    ("IPDB-edg-csv", "https://raw.githubusercontent.com/ymyuuu/IPDB/main/BestEDG/ipv4.csv", "edg"),
    ("IPDB-gc-v4", "https://raw.githubusercontent.com/ymyuuu/IPDB/main/BestGC/bestgcv4.txt", "gc"),
    ("IPDB-gc-v6", "https://raw.githubusercontent.com/ymyuuu/IPDB/main/BestGC/bestgcv6.txt", "gc"),
    ("IPDB-gc-csv-v4", "https://raw.githubusercontent.com/ymyuuu/IPDB/main/BestGC/gcv4.csv", "gc"),
    ("IPDB-gc-csv-v6", "https://raw.githubusercontent.com/ymyuuu/IPDB/main/BestGC/gcv6.csv", "gc"),
    ("IPDB-proxy-country", "https://raw.githubusercontent.com/ymyuuu/IPDB/main/BestProxy/bestproxy%26country.txt", "proxy"),
    ("IPDB-proxy-file", "https://raw.githubusercontent.com/ymyuuu/IPDB/main/BestProxy/bestproxy.txt", "proxy"),
    ("IPDB-proxy-list", "https://raw.githubusercontent.com/ymyuuu/IPDB/main/BestProxy/proxy.txt", "proxy"),
    ("IPDB-proxy-csv", "https://raw.githubusercontent.com/ymyuuu/IPDB/main/BestProxy/proxy.csv", "proxy"),
    ("IPDB-root-bestproxy", "https://raw.githubusercontent.com/ymyuuu/IPDB/main/bestproxy.txt", "proxy"),
    ("IPDB-root-proxy", "https://raw.githubusercontent.com/ymyuuu/IPDB/main/proxy.txt", "proxy"),
    ("CF-official-ips-v4", "https://www.cloudflare.com/ips-v4", "cidr4"),
    ("CF-official-ips-v6", "https://www.cloudflare.com/ips-v6", "cidr6"),
    ("bestcf-vps789-top10", BESTCF_RAW + "/vps789/top10.txt", "ip"),
    ("bestcf-vps789-top20", BESTCF_RAW + "/vps789/top20.txt", "ip"),
    ("bestcf-vps789-top50", BESTCF_RAW + "/vps789/top50.txt", "ip"),
    ("bestcf-s5gy-mini", BESTCF_RAW + "/s5gy/mini.txt", "ip"),
    ("bestcf-tiancheng-mini", BESTCF_RAW + "/tiancheng/mini.txt", "ip"),
    ("bestcf-tiancheng2-mini", BESTCF_RAW + "/tiancheng2/mini.txt", "ip"),
    ("bestcf-tiancheng2-HK@HK", BESTCF_RAW + "/tiancheng2/hk.txt", "ip"),
    ("bestcf-tiancheng2-SG@SG", BESTCF_RAW + "/tiancheng2/sg.txt", "ip"),
    ("bestcf-tiancheng2-US@US", BESTCF_RAW + "/tiancheng2/us.txt", "ip"),
    ("bestcf-tiancheng3-mini", BESTCF_RAW + "/tiancheng3/mini.txt", "ip"),
    ("bestcf-random-region-mix", BESTCF_RAW + "/random-region/mix.txt", "ip"),
    ("bestcf-random-region-mix2", BESTCF_RAW + "/random-region/mix2.txt", "ip"),
    ("bestcf-warp-masque-443", BESTCF_RAW + "/WARP/WARP-MASQUE-IPs-443.txt", "warp"),
    ("bestcf-warp-masque-8443", BESTCF_RAW + "/WARP/WARP-MASQUE-IPs-8443.txt", "warp"),
    ("bestcf-warp-mini", BESTCF_RAW + "/WARP/WARP-MINI.txt", "warp"),
    ("bestcf-warp-mini-443", BESTCF_RAW + "/WARP/WARP-MINI-443.txt", "warp"),
    ("bestcf-warp-mini-8443", BESTCF_RAW + "/WARP/WARP-MINI-8443.txt", "warp"),
    ("bestcf-cidr-all", BESTCF_RAW + "/CIDR/all.txt", "cidr4"),
    ("bestcf-cidr-core", BESTCF_RAW + "/CIDR/core.txt", "cidr4"),
    ("bestcf-cidr-highbw", BESTCF_RAW + "/CIDR/high-bandwidth.txt", "cidr4"),
    ("bestcf-cidr-lowblock", BESTCF_RAW + "/CIDR/low-blocking.txt", "cidr4"),
    ("bestcf-cidr-lowlat", BESTCF_RAW + "/CIDR/low-latency.txt", "cidr4"),
    ("bestcf-cidr-success", BESTCF_RAW + "/CIDR/success.txt", "cidr4"),
    ("bestcf-cidr-warp", BESTCF_RAW + "/CIDR/WARP-MASQUE-CIDRs.txt", "cidr4"),
    ("domain-checked", BESTCF_RAW + "/domain/Domain-Checked.txt", "domain"),
    ("domain-all", BESTCF_RAW + "/domain/all.txt", "domain"),
    ("domain-mini", BESTCF_RAW + "/domain/mini.txt", "domain"),
    ("domain-asia", BESTCF_RAW + "/domain/Domain-Asia.txt", "domain"),
    ("domain-top", BESTCF_RAW + "/domain/Domain-TOP.txt", "domain"),
    ("domain-ai-vps789", BESTCF_RAW + "/domain/Domain-AI-VPS789.txt", "domain"),
    ("domain-ygkkk", BESTCF_RAW + "/domain/ygkkk/all.txt", "domain"),
    ("domain-qms", BESTCF_RAW + "/domain/qms/all.txt", "domain"),
    ("domain-senflare", BESTCF_RAW + "/domain/senflare/all.txt", "domain"),
    ("domain-wuya", BESTCF_RAW + "/domain/wuya/all.txt", "domain"),
    ("domain-ircf", BESTCF_RAW + "/domain/ircf/all.txt", "domain"),
    ("domain-fiatnorm", BESTCF_RAW + "/domain/fiatnorm/all.txt", "domain"),
]

CN_NAME = {"美国": "US", "香港": "HK", "港岛": "HK", "新加坡": "SG", "日本": "JP", "韩国": "KR", "台湾": "TW", "德国": "DE", "法国": "FR", "英国": "GB", "荷兰": "NL", "加拿大": "CA", "澳大利亚": "AU", "印度": "IN", "俄罗斯": "RU", "巴西": "BR", "意大利": "IT", "西班牙": "ES", "瑞士": "CH", "瑞典": "SE", "挪威": "NO", "芬兰": "FI", "丹麦": "DK", "波兰": "PL", "土耳其": "TR", "阿联酋": "AE", "泰国": "TH", "越南": "VN", "马来西亚": "MY", "印尼": "ID", "菲律宾": "PH", "卢森堡": "LU", "奥地利": "AT", "爱尔兰": "IE", "哈萨克斯坦": "KZ", "乌克兰": "UA"}
AIRPORT = {"LAX": "US", "SJC": "US", "SEA": "US", "ORD": "US", "DFW": "US", "IAD": "US", "EWR": "US", "JFK": "US", "SFO": "US", "MIA": "US", "ATL": "US", "NRT": "JP", "HND": "JP", "KIX": "JP", "SIN": "SG", "HKG": "HK", "TPE": "TW", "ICN": "KR", "FRA": "DE", "AMS": "NL", "LHR": "GB", "CDG": "FR", "SYD": "AU", "YYZ": "CA"}
RE_IPV4 = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
RE_HOST = re.compile(r"(?i)\b(?:[a-z0-9-]+\.)+[a-z]{2,}\b")

def fetch(url):
    last = None
    for _ in range(3):
        try:
            req = Request(url, headers=UA)
            with urlopen(req, timeout=25) as r:
                return r.read().decode("utf-8", "ignore")
        except Exception as e:
            last = e
    raise last

VALID_CC = {"US","HK","SG","JP","KR","TW","DE","FR","GB","NL","CA","AU","IN","RU","BR","IT","ES","CH","SE","NO","FI","DK","PL","TR","AE","TH","VN","MY","ID","PH","LU","AT","IE","KZ","UA","CN","LA","LV","AR","MX","ZA","EG","NG","CL","CO","PE","NZ","PT","BE","CZ","HU","RO","GR","IL","SA","QA","KW","OM","BD","PK","LK","MM","KH","UZ","AZ","GE","RS","HR","BG","SK","SI","LT","EE","IS","MT","CY"}
def extract_region(text, fallback=None):
    if not text:
        return fallback
    m = re.search(r"#\s*([A-Z]{2})(?:[-_\s]|$)", text)
    if m and m.group(1) in VALID_CC:
        return m.group(1)
    if "|" in text:
        for part in text.split("|"):
            p = part.strip().strip("[](){} ")
            toks = p.split()
            if toks and toks[-1] in VALID_CC and re.fullmatch(r"[A-Z]{2}", toks[-1]):
                if len(toks) == 1 or toks[-2] in CN_NAME:
                    return toks[-1]
    for cn, cc in CN_NAME.items():
        if cn in text:
            return cc
    for tok in re.findall(r"\b[A-Z]{3}\b", text):
        if tok in AIRPORT:
            return AIRPORT[tok]
    return fallback

def parse_line(line):
    line = line.strip().strip(",")
    if not line or line.startswith(("ipv4.list", "ipv6.list", "domain.list", "#")):
        return None
    m = re.match(r"\[([0-9a-fA-F:]+)\](?::(\d+))?", line)
    if m:
        try:
            ip = ipaddress.ip_address(m.group(1))
            return ("ipv6", ip.compressed, m.group(2), line)
        except ValueError:
            return None
    m = re.match(r"^([^\s:#|,]+)(?::(\d{1,5}))?", line)
    if not m:
        return None
    host, port = m.group(1), m.group(2)
    try:
        ip = ipaddress.ip_address(host)
        return (("ipv4" if ip.version == 4 else "ipv6"), ip.compressed, port, line)
    except ValueError:
        pass
    if RE_HOST.fullmatch(host) and not RE_IPV4.fullmatch(host):
        return ("domain", host.lower(), port, line)
    m4 = RE_IPV4.search(line)
    if m4:
        try:
            ip = ipaddress.ip_address(m4.group(0))
            return ("ipv4", ip.compressed, None, line)
        except ValueError:
            pass
    return None

def main():
    now = datetime.now(BJ).strftime("%Y-%m-%d_%H:%M")
    ip_rec = {}
    proxy_rec = {}
    cat_rec = {"ali": {}, "edg": {}, "gc": {}, "warp": {}, "cfull": {}}
    dom_rec = {}
    cidr4, cidr6 = set(), set()
    stats = {}
    for name, url, kind in SOURCES:
        fallback = name.rsplit("@", 1)[1] if "@" in name else None
        cnt = Counter()
        try:
            text = fetch(url)
        except Exception as e:
            stats[name] = {"url": url, "ok": False, "error": str(e)[:120]}
            print(f"[FAIL] {name}: {e}")
            continue
        for line in text.splitlines():
            if kind in ("cidr4", "cidr6"):
                s = line.strip()
                try:
                    net = ipaddress.ip_network(s, strict=False)
                    (cidr4 if net.version == 4 else cidr6).add(str(net))
                    cnt["cidr"] += 1
                except ValueError:
                    pass
                continue
            parsed = parse_line(line)
            if not parsed:
                continue
            pkind, host, port, raw = parsed
            region = extract_region(raw, fallback)
            if pkind in ("ipv4", "ipv6"):
                target = proxy_rec if kind == "proxy" else (cat_rec[kind] if kind in cat_rec else ip_rec)
                rec = target.setdefault(host, {"region": Counter(), "ports": set(), "sources": set()})
                if region:
                    rec["region"][region] += 1
                if port:
                    rec["ports"].add(port)
                rec["sources"].add(name)
                cnt[pkind] += 1
            elif pkind == "domain":
                if host == "bestcf.tools12345.com":
                    continue
                rec = dom_rec.setdefault(host, {"ports": set(), "sources": set(), "region": Counter()})
                if port:
                    rec["ports"].add(port)
                if region:
                    rec["region"][region] += 1
                rec["sources"].add(name)
                cnt["domain"] += 1
        stats[name] = {"url": url, "ok": True, "found": dict(cnt)}
        print(f"[OK] {name}: {dict(cnt)}")

    def fmt_ip(ip, rec):
        cc = rec["region"].most_common(1)[0][0] if rec["region"] else None
        host = f"[{ip}]:443" if ":" in ip else f"{ip}:443"
        return f"{host}#{cc}" if cc else host

    def sort4(lst):
        return sorted(lst, key=lambda x: tuple(int(p) for p in x.split(".")))

    v4 = sort4([ip for ip in ip_rec if ":" not in ip])
    v6 = sorted([ip for ip in ip_rec if ":" in ip])
    with open("ipv4.txt", "w", encoding="utf-8") as f:
        f.write(f"ipv4.list.updated.at#Upd{now}\n")
        for ip in v4:
            f.write(fmt_ip(ip, ip_rec[ip]) + "\n")
    with open("ipv6.txt", "w", encoding="utf-8") as f:
        f.write(f"ipv6.list.updated.at#Upd{now}\n")
        for ip in v6:
            f.write(fmt_ip(ip, ip_rec[ip]) + "\n")
    with open("ipv4_ports.txt", "w", encoding="utf-8") as f:
        f.write(f"ipv4.ports.list.updated.at#Upd{now}\n")
        rows = set()
        for ip in v4:
            ports = ip_rec[ip]["ports"] or {"443"}
            cc = ip_rec[ip]["region"].most_common(1)[0][0] if ip_rec[ip]["region"] else None
            for p in ports:
                rows.add(f"{ip}:{p}" + (f"#{cc}" if cc else ""))
        for r in sorted(rows):
            f.write(r + "\n")
    with open("proxy_ipv4.txt", "w", encoding="utf-8") as f:
        f.write(f"proxy.ipv4.list.updated.at#Upd{now}\n")
        for ip in sort4([i for i in proxy_rec if ":" not in i]):
            f.write(fmt_ip(ip, proxy_rec[ip]) + "\n")
    with open("domains.txt", "w", encoding="utf-8") as f:
        f.write(f"domain.list.updated.at#Upd{now}\n")
        for h in sorted(dom_rec):
            cc = dom_rec[h]["region"].most_common(1)[0][0] if dom_rec[h]["region"] else None
            f.write(f"{h}:443" + (f"#{cc}" if cc else "") + "\n")
    with open("cidr_ipv4.txt", "w", encoding="utf-8") as f:
        for n in sorted(cidr4):
            f.write(n + "\n")
    with open("cidr_ipv6.txt", "w", encoding="utf-8") as f:
        for n in sorted(cidr6):
            f.write(n + "\n")
    # 总表 (IP+域名, 带地区码) 与无地区码版
    all_rows, plain_rows = [], []
    for ip in v4 + v6:
        r = fmt_ip(ip, ip_rec[ip])
        all_rows.append(r)
        plain_rows.append(r.split("#")[0])
    for h in sorted(dom_rec):
        cc = dom_rec[h]["region"].most_common(1)[0][0] if dom_rec[h]["region"] else None
        all_rows.append(f"{h}:443" + (f"#{cc}" if cc else ""))
        plain_rows.append(f"{h}:443")
    with open("all.txt", "w", encoding="utf-8") as f:
        f.write(f"all.list.updated.at#Upd{now}\n")
        for r in all_rows:
            f.write(r + "\n")
    with open("all_no_region.txt", "w", encoding="utf-8") as f:
        f.write(f"all.no.region.list.updated.at#Upd{now}\n")
        for r in plain_rows:
            f.write(r + "\n")
    os.makedirs("by-region", exist_ok=True)
    for old in os.listdir("by-region"):
        os.remove(os.path.join("by-region", old))
    by_region = defaultdict(list)
    for ip in v4 + v6:
        if ip_rec[ip]["region"]:
            by_region[ip_rec[ip]["region"].most_common(1)[0][0]].append(fmt_ip(ip, ip_rec[ip]))
    for cc, rows in sorted(by_region.items()):
        with open(f"by-region/{cc}.txt", "w", encoding="utf-8") as f:
            for r in sorted(rows):
                f.write(r + "\n")
    cat_counts = {}
    for cat, rec in cat_rec.items():
        c4 = sort4([i for i in rec if ":" not in i])
        c6 = sorted([i for i in rec if ":" in i])
        cat_counts[cat] = {"ipv4": len(c4), "ipv6": len(c6)}
        if c4:
            with open(f"{cat}_ipv4.txt", "w", encoding="utf-8") as f:
                f.write(f"{cat}.ipv4.list.updated.at#Upd{now}\n")
                for ip in c4:
                    if cat == "warp":
                        cc = rec[ip]["region"].most_common(1)[0][0] if rec[ip]["region"] else None
                        for pt in sorted(rec[ip]["ports"] or {"443"}):
                            f.write(f"{ip}:{pt}" + (f"#{cc}" if cc else "") + "\n")
                    else:
                        f.write(fmt_ip(ip, rec[ip]) + "\n")
        if c6:
            with open(f"{cat}_ipv6.txt", "w", encoding="utf-8") as f:
                f.write(f"{cat}.ipv6.list.updated.at#Upd{now}\n")
                for ip in c6:
                    f.write(fmt_ip(ip, rec[ip]) + "\n")
    summary = {
        "updated_at_beijing": now,
        "ipv4_unique": len(v4),
        "ipv6_unique": len(v6),
        "domains_unique": len(dom_rec),
        "all_total": len(all_rows),
        "proxy_ipv4_unique": sum(1 for i in proxy_rec if ":" not in i),
        "categories": cat_counts,
        "cidr_ipv4": len(cidr4),
        "cidr_ipv6": len(cidr6),
        "regions": {cc: len(rows) for cc, rows in sorted(by_region.items())},
        "sources_ok": sum(1 for s in stats.values() if s["ok"]),
        "sources_total": len(stats),
        "sources": stats,
    }
    with open("stats.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    print(json.dumps({k: summary[k] for k in summary if k != "sources"}, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
