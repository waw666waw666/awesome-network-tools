# 网络诊断

> [返回主页](./README.md)

| 网站 | 主要功能 | 免费限制 | 使用提醒 |
| :--- | :--- | :--- | :--- |
| [Globalping](https://globalping.io/) | 从全球探针执行 Ping、Traceroute、MTR、DNS、HTTP 测试 | 未登录每小时 250 次、每次最多 50 个探针；免费账号每小时 500 次、最多 500 个探针 | 每个探针都可能消耗一次测试额度；目标应属于自己或已获授权 |
| [Check-Host](https://check-host.net/) | IP 信息、全球 Ping、HTTP、DNS、TCP/UDP 端口和子网工具 | 网页免费；提供 API；固定配额未公开 | 端口和主机检查属于远端探测，必须确认授权 |
| [Ping.pe](https://ping.pe/) | 170+ 地点的 Ping、MTR、TCP、DNS、BGP 测试 | 网页免费；API 和频率限制未在首页明确公开 | 远端节点看到的是测试节点到目标的路径，不是本机路径 |
| [RIPEstat](https://stat.ripe.net/) | BGP、ASN、IP 前缀、DNS、地理和注册信息 | API 无总请求上限；单 IP 最多 8 个并发；长期高频需登记 | 适合查公网路由与 ASN，不替代本地抓包或运营商工单 |
| [BGP.tools](https://bgp.tools/) | 近实时 BGP、ASN、前缀、网络关系和路由状态 | 基础界面免费；监控、脚本/API 属于付费功能 | 结果是公网路由观察，不代表每个终端用户的实际路径 |
| [NetChecks.org](https://netchecks.org/) | Ping、Traceroute、DNS、WHOIS、黑名单、TCP 端口、HTTP 头、SSL、Geo-IP、测速等 | 免费、免账号；支持自托管；固定配额未公开 | 多数检查由服务器执行，目标和探针位置要看页面说明 |
| [NetTools.tech](https://nettools.tech/tools) | Ping、Traceroute、端口、WHOIS、网络信息和内置终端 | 免费、免账号；工具可能因外部数据源变化而调整 | 只对自己或获授权的资产做扫描、端口和暴露面检查 |

## 结果怎么读

- Ping 超时不等于主机离线，可能是防火墙屏蔽 ICMP。
- 远端 HTTP/TCP 结果说明“探针到目标”的情况，不等于“本机到目标”。
- BGP、WHOIS、地理和 ASN 数据有缓存、归属变更和数据库误差，重要故障要结合本地证据复核。

