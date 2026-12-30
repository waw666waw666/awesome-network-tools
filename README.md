# 网络诊断网站聚合

一个只收录**可直接访问网站**的网络诊断工具导航，帮助用户快速找到 IP 检测、隐私泄漏、DNS、测速、路由和网站安全工具。

本项目只做网站聚合与信息整理，不收录源码仓库、安装包，也不代理用户的检测请求。打开本页后直接向下滚动即可按用途找到网站。

> 免费限制按公开页面整理；未写固定数字时，表示网站没有公开稳定配额，仍可能存在频控、排队或地区限制。

## 快速目录

| 分类 | 直接跳转 |
| :--- | :---: |
| IP 与隐私泄漏 | [查看](#一ip-与隐私泄漏) |
| DNS 与域名 | [查看](#二dns-与域名) |
| 网络测速 | [查看](#三网络测速) |
| 网络诊断 | [查看](#四网络诊断) |
| 网站与传输安全 | [查看](#五网站与传输安全) |

## 一、IP 与隐私泄漏

| 网站 | 主要功能 | 免费限制 | 隐私提醒 |
| :--- | :--- | :--- | :--- |
| [IPLeak](https://ipleak.net/) | 公网 IP、DNS、WebRTC、IPv4/IPv6 和 Torrent 地址检测 | 网页免费；JSON 接口无需 Key；未公布固定配额 | 页面会接收当前连接的 IP，并通过 DNS/WebRTC 探针判断泄漏 |
| [BrowserLeaks](https://browserleaks.com/) | IP、DNS、WebRTC、IPv6、TLS、Canvas、字体和浏览器指纹 | 网页免费免登录；未公布固定配额 | 会主动读取浏览器能力和指纹特征，适合做隐私暴露面排查 |
| [DNSLeakTest](https://dnsleaktest.com/) | Standard/Extended DNS 泄漏检测 | 免费免登录；未公布固定配额 | 通过随机 DNS 查询域名识别实际解析服务器 |
| [Amnezia CheckUp](https://amnezia.org/checkup) | IP 信誉、DNS、IPv6、WebRTC 一站式检测 | 免费；无需账号；官方称不保存检测历史 | 检测结果在第三方页面会话中生成，仍会看到当前公网 IP |
| [IPinfo](https://ipinfo.io/) | IP 地理位置、ASN、运营商、托管和隐私网络信息 | Lite 免费层；国家级定位和基础 ASN 可用，详细字段受计划限制 | 查询 IP 会发送到 IPinfo；正式集成前应核对账户和归属条款 |
| [ipify](https://www.ipify.org/) | 获取 IPv4/IPv6 公网地址，支持文本、JSON、JSONP | 无 Key；官方宣称无固定请求限制 | 只返回请求来源 IP，不提供完整隐私画像 |
| [MyIP / IPCheck.ing](https://ipcheck.ing/) | 多源 IP、DNS/WebRTC 泄漏、测速、全球 Ping、MTR、Whois 和可达性 | 官网可直接使用；具体功能可能受浏览器或第三方服务影响 | 综合页面会调用多个检测来源，使用前查看页面隐私说明 |
| [HackMyIP](https://hackmyip.com/) | IP、代理/VPN、DNS/WebRTC、WHOIS、黑名单和数据泄露工具 | 免费免注册；部分接口有访问频控 | 站点会处理查询 IP；不要输入账号密码或其他敏感资料 |
| [packet.guru](https://packet.guru/) | IP、DNS、Ping、Traceroute、端口、指纹、TLS、ECH 和隐私/信任检查 | 网页免费；无需账号；固定配额未公开 | 站点隐私政策说明会处理诊断请求和部分匿名遥测 |
| [TrustMyIP](https://trustmyip.com/tools) | IP、网络诊断、隐私泄漏、浏览器指纹、DNS、SSL 和开发工具 | 官网宣称免费、免账号、无使用限制 | 浏览器侧工具和服务器侧工具的数据路径不同，应按具体工具说明判断 |

## 二、DNS 与域名

| 网站 | 主要功能 | 免费限制 | 隐私提醒 |
| :--- | :--- | :--- | :--- |
| [DNSChecker](https://dnschecker.org/) | 100+ 全球 DNS 节点检查 A、AAAA、CNAME、MX、TXT、DNSKEY 等记录传播 | 免费网页；未公布固定配额 | 查询的域名会发送到网站及其 DNS 节点 |
| [WhatsMyDNS](https://www.whatsmydns.net/) | 多国家 DNS 传播地图和记录查询 | 免费网页；未公布固定配额 | 适合公开域名；不要把内部域名提交给第三方 |
| [Nslookup.io](https://www.nslookup.io/) | A/AAAA/MX/TXT/NS/SOA 等记录查询，可选公共、权威和全球 DNS | 基础查询免费；监控和 API 属于独立功能 | 查询域名会被服务端处理；内部域名应改用本机工具 |
| [DNSViz](https://dnsviz.net/) | DNSSEC 信任链可视化、解析路径和配置错误分析 | 免费公开扫描；有排队和资源限制 | 只提交可公开测试的域名 |
| [MXToolbox](https://mxtoolbox.com/) | DNS、MX、SPF、DKIM、DMARC、黑名单和邮件诊断 | 基础网页工具免费；监控和投递服务收费 | 邮件域名和服务器信息会发送到其检测服务 |
| [RIPEstat](https://stat.ripe.net/) | IP/ASN、BGP、DNS、地理、注册信息和 Abuse 联系人 | 公共查询；API 长期高频使用需登记，存在并发限制 | 查询资源通常是公开网络信息，但仍应避免提交内部资产 |
| [NetTools.tech](https://nettools.tech/tools) | DNS、邮件、IP、网络诊断、安全和网站检查 | 免费、免账号；具体工具可能因外部数据源变化而调整 | 服务器侧工具会处理目标和缩短后的来源 IP |

## 三、网络测速

| 网站 | 主要功能 | 免费限制 | 隐私/流量提醒 |
| :--- | :--- | :--- | :--- |
| [Speedtest by Ookla](https://www.speedtest.net/) | 下载、上传、Ping、服务器选择和结果分享 | 网页免费；账号可选；有广告 | 测试会上传/下载数据，并处理连接与设备信息 |
| [Fast.com](https://fast.com/) | 以 Netflix 节点为主测下载；展开后显示上传、未加载/加载延迟 | 免费、免登录、无广告；面向个人估算 | 主要连接 Netflix 服务器，结果不等于所有目的地的速度 |
| [Cloudflare Speed Test](https://speed.cloudflare.com/) | 下载、上传、延迟、抖动、丢包、流媒体/游戏/视频会议质量 | 免费免登录；单次测试可能使用约 200 MB | 会处理 IP、城市和 ASN，并共享匿名测量信息 |
| [M-Lab NDT](https://speed.measurementlab.net/) | 下载、上传、往返延迟、丢包和路径信息 | 免费、无需 API Key | M-Lab 是公开互联网测量平台，使用前应阅读其数据政策 |
| [Speednetz](https://speednetz.com/tools) | IP、DNS、Ping、Traceroute、WebRTC/DNS 泄漏、测速和历史结果 | 网页免费、免账号；额度未公开 | 具体检测可能在浏览器或服务端执行，按页面说明判断 |
| [Leneex Tools](https://leneex.com/tools) | 网络诊断、DNS、SSL、邮件、网站检查和开发工具 | 免费、免注册；固定配额未公开 | 服务器侧检测会接收用户提交的目标 |

## 四、网络诊断

| 网站 | 主要功能 | 免费限制 | 使用提醒 |
| :--- | :--- | :--- | :--- |
| [VPNSmith WireGuard handshake troubleshooting](https://www.vpnsmith.com/en/blog/wireguard-handshake-troubleshooting-2026) | WireGuard 握手故障排查指南和 `wg show` 输出阅读器 | 免费、免账号 | 阅读器在浏览器中分析输出；公开分享前移除 IP 地址和公钥，切勿分享私钥 |
| [Globalping](https://globalping.io/) | 从全球探针执行 Ping、Traceroute、MTR、DNS、HTTP 测试 | 未登录每小时 250 次、每次最多 50 个探针；免费账号每小时 500 次、最多 500 个探针 | 每个探针都可能消耗一次测试额度；目标应属于自己或已获授权 |
| [Check-Host](https://check-host.net/) | IP 信息、全球 Ping、HTTP、DNS、TCP/UDP 端口和子网工具 | 网页免费；提供 API；固定配额未公开 | 端口和主机检查属于远端探测，必须确认授权 |
| [Ping.pe](https://ping.pe/) | 170+ 地点的 Ping、MTR、TCP、DNS、BGP 测试 | 网页免费；API 和频率限制未在首页明确公开 | 远端节点看到的是测试节点到目标的路径，不是本机路径 |
| [RIPEstat](https://stat.ripe.net/) | BGP、ASN、IP 前缀、DNS、地理和注册信息 | API 无总请求上限；单 IP 最多 8 个并发；长期高频需登记 | 适合查公网路由与 ASN，不替代本地抓包或运营商工单 |
| [BGP.tools](https://bgp.tools/) | 近实时 BGP、ASN、前缀、网络关系和路由状态 | 基础界面免费；监控、脚本/API 属于付费功能 | 结果是公网路由观察，不代表每个终端用户的实际路径 |
| [NetChecks.org](https://netchecks.org/) | Ping、Traceroute、DNS、WHOIS、黑名单、TCP 端口、HTTP 头、SSL、Geo-IP、测速等 | 免费、免账号；支持自托管；固定配额未公开 | 多数检查由服务器执行，目标和探针位置要看页面说明 |
| [NetTools.tech](https://nettools.tech/tools) | Ping、Traceroute、端口、WHOIS、网络信息和内置终端 | 免费、免账号；工具可能因外部数据源变化而调整 | 只对自己或获授权的资产做扫描、端口和暴露面检查 |

## 五、网站与传输安全

| 网站 | 主要功能 | 免费限制 | 使用提醒 |
| :--- | :--- | :--- | :--- |
| [WebPageTest](https://www.webpagetest.org/) | 真实浏览器、设备、地区、网络条件、瀑布图和 Core Web Vitals | 可免费测试；账号可解锁更多配置和历史能力 | 测试会让第三方节点访问目标页面，私有站点不要随意提交 |
| [GTmetrix](https://gtmetrix.com/) | Lighthouse、性能诊断、远程地点、监控和报告 | 游客可生成基础报告；免费账户当前为每月 5 次测试的限时试行，额度可能调整 | 测试目标 URL 会发送给 GTmetrix，报告可能被保存一段时间 |
| [Qualys SSL Labs](https://www.ssllabs.com/ssltest/) | 深度 SSL/TLS/PKI 配置评估 | 免费公开站点扫描；不做漏洞利用；有排队和频控 | 仅测试公开服务，扫描前确认域名归属和授权 |
| [SecurityHeaders](https://securityheaders.com/) | HTTP 安全响应头评分和缺失项说明 | 免费网页评分；API 和自动化能力另计 | 只读取公开 HTTP 响应头，不代表完整渗透测试 |
| [Cloudflare Browser Check](https://www.cloudflare.com/ssl/encrypted-sni/) | Secure DNS、DNSSEC、TLS 1.3、ECH/SNI 检查 | 免费免登录；页面可能超时或限制近期重复测试 | 这是浏览器/解析能力检查，不是对所有网站的安全保证 |
| [packet.guru](https://packet.guru/) | SSL、HTTP 头、ECH、子域名和浏览器/传输指纹检查 | 网页免费；固定配额未公开 | 结果来自其服务端和浏览器侧检查，查看隐私政策后再提交敏感域名 |

## 使用提醒

- 目录中的链接均指向原网站，检测结果由原网站直接生成。
- 测速会消耗流量；移动网络不要连续重复测速。
- 远端 Ping、Traceroute、HTTP、端口和 SSL 结果说明“探针到目标”的情况，不等于“本机到目标”。
- 不要在第三方检测网站输入密码、Cookie、Token、私钥、内网地址或未公开业务信息。
- 端口、Traceroute、HTTP、SSL 和暴露面检查只允许针对自己拥有或明确获授权的目标。

## 链接巡检

```powershell
python scripts/check_links.py
```

巡检脚本只检查目录中网站的 HTTP 状态和跨域名重定向，不执行端口扫描、IP 探测或测速。

## 详细分类页

- [IP_PRIVACY.md](./IP_PRIVACY.md)
- [DNS_DOMAIN.md](./DNS_DOMAIN.md)
- [SPEED.md](./SPEED.md)
- [NETWORK_DIAGNOSTICS.md](./NETWORK_DIAGNOSTICS.md)
- [WEB_SECURITY.md](./WEB_SECURITY.md)
- [DISCLAIMER.md](./DISCLAIMER.md)

## 许可证

- 代码和链接巡检脚本：MIT，见 [LICENSE](./LICENSE)。
- Markdown 文档和目录整理内容：CC BY 4.0，见 [LICENSE-DOCS.md](./LICENSE-DOCS.md)。
- 目录中的网站名称、商标和页面内容归各自网站权利人所有。

