# DNS 与域名

> [返回主页](./README.md)

| 网站 | 主要功能 | 免费限制 | 隐私提醒 |
| :--- | :--- | :--- | :--- |
| [DNSChecker](https://dnschecker.org/) | 100+ 全球 DNS 节点检查 A、AAAA、CNAME、MX、TXT、DNSKEY 等记录传播 | 免费网页；未公布固定配额 | 查询的域名会发送到网站及其 DNS 节点 |
| [WhatsMyDNS](https://www.whatsmydns.net/) | 多国家 DNS 传播地图和记录查询 | 免费网页；未公布固定配额 | 适合公开域名；不要把内部域名提交给第三方 |
| [Nslookup.io](https://www.nslookup.io/) | A/AAAA/MX/TXT/NS/SOA 等记录查询，可选公共、权威和全球 DNS | 基础查询免费；监控和 API 属于独立功能 | 查询域名会被服务端处理；内部域名应改用本机工具 |
| [DNSViz](https://dnsviz.net/) | DNSSEC 信任链可视化、解析路径和配置错误分析 | 免费公开扫描；有排队和资源限制 | 只提交可公开测试的域名 |
| [MXToolbox](https://mxtoolbox.com/) | DNS、MX、SPF、DKIM、DMARC、黑名单和邮件诊断 | 50+ 基础网页工具免费；监控和投递服务收费 | 邮件域名和服务器信息会发送到其检测服务 |
| [RIPEstat](https://stat.ripe.net/) | IP/ASN、BGP、DNS、地理、注册信息和 Abuse 联系人 | 公共查询；API 长期高频使用需登记，存在并发限制 | 查询资源通常是公开网络信息，但仍应避免提交内部资产 |
| [NetTools.tech](https://nettools.tech/tools) | DNS、邮件、IP、网络诊断、安全和网站检查 | 免费、免账号；具体工具可能因外部数据源变化而调整 | 服务器侧工具会处理目标和缩短后的来源 IP，浏览器侧工具路径不同 |

## 使用建议

- DNS 记录刚修改时，用 DNSChecker 和 WhatsMyDNS 做多地区交叉确认。
- DNSSEC 链异常时，用 DNSViz 看具体断点，不要只看单个 A 记录。
- 邮件投递问题同时检查 MX、SPF、DKIM、DMARC 和黑名单，不要只看 DNS 传播。

