# 我的 Cloudflare 优选 IP + 优选域名聚合

以 [joname1/BestCFip](https://github.com/joname1/BestCFip) 为主源，把多家优选源的 IP 和域名
汇到一起、**按 IP / 主机名自动去重**、**保留地区代码**（如 `HK`、`US`），每小时自动更新。

## 发布地址

> 每小时自动更新。

**总链接（所有 IP + 域名）**

- 全部（带地区码）：https://raw.githubusercontent.com/qjt0409/CFcdn/main/all.txt
- 全部（无地区码）：https://raw.githubusercontent.com/qjt0409/CFcdn/main/all_no_region.txt

**分项**

- IPv4：https://raw.githubusercontent.com/qjt0409/CFcdn/main/ipv4.txt
- IPv6：https://raw.githubusercontent.com/qjt0409/CFcdn/main/ipv6.txt
- 优选域名：https://raw.githubusercontent.com/qjt0409/CFcdn/main/domains.txt
- IPv4 保留原始端口版：https://raw.githubusercontent.com/qjt0409/CFcdn/main/ipv4_ports.txt
- 反代 IP：https://raw.githubusercontent.com/qjt0409/CFcdn/main/proxy_ipv4.txt
- WARP：https://raw.githubusercontent.com/qjt0409/CFcdn/main/warp_ipv4.txt ｜ 阿里：https://raw.githubusercontent.com/qjt0409/CFcdn/main/ali_ipv4.txt ｜ Edge：https://raw.githubusercontent.com/qjt0409/CFcdn/main/edg_ipv4.txt ｜ Google：https://raw.githubusercontent.com/qjt0409/CFcdn/main/gc_ipv4.txt
- CIDR 段：https://raw.githubusercontent.com/qjt0409/CFcdn/main/cidr_ipv4.txt ｜ https://raw.githubusercontent.com/qjt0409/CFcdn/main/cidr_ipv6.txt

**每个地区一个链接**

- AE：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/AE.txt
- AT：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/AT.txt
- AU：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/AU.txt
- BR：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/BR.txt
- CA：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/CA.txt
- CH：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/CH.txt
- CN：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/CN.txt
- DE：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/DE.txt
- DK：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/DK.txt
- ES：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/ES.txt
- FI：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/FI.txt
- FR：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/FR.txt
- GB：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/GB.txt
- HK：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/HK.txt
- IE：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/IE.txt
- IN：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/IN.txt
- IT：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/IT.txt
- JP：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/JP.txt
- KR：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/KR.txt
- KZ：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/KZ.txt
- MY：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/MY.txt
- NL：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/NL.txt
- NO：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/NO.txt
- PH：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/PH.txt
- PL：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/PL.txt
- RU：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/RU.txt
- SE：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/SE.txt
- SG：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/SG.txt
- TH：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/TH.txt
- TR：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/TR.txt
- TW：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/TW.txt
- UA：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/UA.txt
- US：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/US.txt
- VN：https://raw.githubusercontent.com/qjt0409/CFcdn/main/by-region/VN.txt

## 输出文件

| 文件 | 内容 |
|---|---|
| `ipv4.txt` | 优选 IPv4，去重后统一 `IP:443#地区码`（格式与主源 BestCFip 一致，去掉随机后缀） |
| `ipv6.txt` | 优选 IPv6，格式 `[IPv6]:443#地区码` |
| `ipv4_ports.txt` | 按 `IP:端口` 去重版，保留各源原始端口（443/8443/2053 等） |
| `domains.txt` | 优选域名，去重后 `域名:443`（有地区码的一并保留） |
| `by-region/HK.txt` 等 | 按地区码分文件（HK / US / SG / JP / KR / TW / DE …） |
| `proxy_ipv4.txt` | IPDB **反代** IP 全集（bestproxy + proxy 列表，非 CF 官方 IP，单独成表） |
| `ali_ipv4.txt` / `edg_ipv4.txt` / `gc_ipv4.txt` | IPDB 的阿里 / Edge / Google 优选，分类单独成表 |
| `warp_ipv4.txt` | bestcf 的 WARP / MASQUE 优选端点（保留 443/8443 端口逐行输出） |
| `cfull_ipv4.txt` | IPDB API 的 CF IPv4 全量列表（其 cfv6 接口返回的是 CIDR 段，已并入 `cidr_ipv6.txt`） |
| `cidr_ipv4.txt` / `cidr_ipv6.txt` | CloudflareSpeedTest 的 CF 官方 CIDR 段（自选测速的候选池，非优选结果） |
| `stats.json` | 每源抓取量、去重后总数、地区分布、失败源清单 |

使用方式与主源相同，推上 GitHub 后 Actions 每小时自动抓取、去重、提交更新, raw 链接随之更新 (CDN 缓存约几分钟), 把链接换成本仓库的 raw 地址即可，例如：

```
https://raw.githubusercontent.com/qjt0409/CFcdn/main/ipv4.txt
https://raw.githubusercontent.com/qjt0409/CFcdn/main/domains.txt
```

## 数据源

- **主源**：joname1/BestCFip（ipv4/ipv6）及其上游 Uouin、ZXW(164746)、HaoGeGe、VPS789、
  WeTest、CloudFlareYes(CMLiusss 系)、FaaS-CN
- **ymyuuu/IPDB**：仓库全部数据文件——BestCF（txt+csv+根目录 bestcf.txt）、BestAli、BestEDG、
  BestGC、BestProxy（txt+csv+带地区码版）与根目录 proxy/bestproxy；API 的 bestcf / bestproxy /
  cfv4 / cfv6 四个类型；其生成脚本 UpBestIP.py 的上游就是它自己的这些分类文件，已全覆盖
- **XIU2/CloudflareSpeedTest**：它是**测速工具**、不是 IP 列表源；仓库里的 ip.txt/ipv6.txt
  是 CF 官方 CIDR 段，本项目只作候选池单独输出，不展开成 IP；官方段同时直连
  cloudflare.com/ips-v4、ips-v6 官方源；其代码里的 cf.xiu2.xyz 是测速地址服务、不是 IP 源
- **free-nodes/bestcf**：仓库内全部子源（cfyes、cmliu/cmliu2、辣椒、辣子鸡、落璃、MoistR、
  Kristi、UOUIN、雨天、IRCF、NiREvil、vvHan、WeTest、Mia、知选网、VPS789 TOP100、Gslege、
  S5公益、天诚 1/2/3，含各自 HK/SG/JP/KR/TW/US 地区分文件）+ 优选域名 domain/* 全部子源
  （全量/迷你/亚洲/TOP/AI、YGKKK、QMS、Senflare、WuYa、IRCF、fiatnorm、Domain-Checked 域名库）、
  VPS789 TOP10/20/50/100、各源 mini 版、random-region 随机地区版、WARP/MASQUE 与 CIDR 分类
- **bestcf README 列举的外部源**：MJZ（联通/电信）、SS（移动）、LZ（电信/联通）、Yuanxiawan、
  CM3、LancelotRar、Senflare、JieChaoCC、Ahang、Einsitang、Hubbylei、天诚4

完整 URL 清单见 `collect.py` 的 `SOURCES`，增删源改那里即可。

## 去重与地区码规则

- IP 按地址本身去重（同一 IP 在多家出现只留一行）；地区码取各源标注里票数最多的一个，
  来源优先级按 `SOURCES` 顺序（主源 BestCFip 在最前）
- 地区码来源：`#HK` 式标注、`| HK |` 独立字段、中文国名（美国→US、香港→HK…）、
  机场码（LAX→US、NRT→JP…）、地区分文件名兜底（hk.txt→HK）
- 域名按主机名去重；源站自身的占位域名不收

## 本地运行

```bash
python3 collect.py
```

无第三方依赖（只用标准库）。任一源失败只跳过并记入 `stats.json`，不影响整体更新。
