# IP 与隐私泄漏

> [返回主页](./README.md)

| 网站 | 主要功能 | 免费限制 | 隐私提醒 |
| :--- | :--- | :--- | :--- |
| [IPLeak](https://ipleak.net/) | 公网 IP、DNS、WebRTC、IPv4/IPv6 和 Torrent 地址检测 | 网页免费；JSON 接口无需 Key；未公布固定配额 | 页面会接收当前连接的 IP，并通过 DNS/WebRTC 探针判断泄漏 |
| [BrowserLeaks](https://browserleaks.com/) | IP、DNS、WebRTC、IPv6、TLS、Canvas、字体和浏览器指纹 | 网页免费免登录；未公布固定配额 | 会主动读取浏览器能力和指纹特征，适合做隐私暴露面排查 |
| [DNSLeakTest](https://dnsleaktest.com/) | Standard/Extended DNS 泄漏检测 | 免费免登录；未公布固定配额 | 通过随机 DNS 查询域名识别实际解析服务器 |
| [Amnezia CheckUp](https://amnezia.org/checkup) | IP 信誉、DNS、IPv6、WebRTC 一站式检测 | 免费；无需账号；官方称不保存检测历史 | 检测结果在第三方页面会话中生成，仍会看到当前公网 IP |
| [IPinfo](https://ipinfo.io/) | IP 地理位置、ASN、运营商、托管和隐私网络信息 | Lite 免费层；国家级定位和基础 ASN 可用，详细字段受计划限制 | 查询 IP 会发送到 IPinfo；正式集成前应核对账户和归属条款 |
| [ipify](https://www.ipify.org/) | 获取 IPv4/IPv6 公网地址，支持文本、JSON、JSONP | 无 Key；官方宣称无固定请求限制 | 只返回请求来源 IP，不提供完整隐私评分 |
| [MyIP / IPCheck.ing](https://ipcheck.ing/) | 多源 IP、DNS/WebRTC 泄漏、测速、全球 Ping、MTR、Whois 和可达性 | 官网可直接使用；具体功能可能受浏览器或第三方服务影响 | 综合页面会调用多个检测来源，使用前查看页面隐私说明 |
| [HackMyIP](https://hackmyip.com/) | IP、代理/VPN、DNS/WebRTC、WHOIS、黑名单和数据泄露工具 | 免费免注册；部分接口有访问频控 | 站点会处理查询 IP；不要输入账号密码或其他敏感资料 |
| [packet.guru](https://packet.guru/) | IP、DNS、Ping、Traceroute、端口、指纹、TLS、ECH 和隐私/信任评分 | 网页免费；无需账号；固定配额未公开 | 站点隐私政策说明会处理诊断请求和部分匿名遥测 |
| [TrustMyIP](https://trustmyip.com/tools) | IP、网络诊断、隐私泄漏、浏览器指纹、DNS、SSL 和开发工具 | 官网宣称免费、免账号、无使用限制 | 浏览器侧工具和服务器侧工具的数据路径不同，应按具体工具说明判断 |

## 适合什么场景

- 代理/VPN 是否泄漏：优先使用 IPLeak、BrowserLeaks、DNSLeakTest、Amnezia CheckUp。
- 需要多源交叉确认：使用 MyIP、HackMyIP 或 packet.guru，再与单项工具对照。
- 只想快速确认公网 IP：使用 ipify 或 IPinfo。

