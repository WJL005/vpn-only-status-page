# VPN-only status page

生成一个**只有连上 VPN 才能访问**的动态状态页，展示隧道接口、网关丢包、流量和容器状态。

## 关键实现

nginx 直接绑定 VPN 地址，不绑 `0.0.0.0`、不绑 `127.0.0.1`：

```nginx
server {
    listen 10.10.71.10:81;
    root /usr/share/nginx/html;
    index index.html;
}
```

三条验收同时成立才算正确：

- 公网 `vpn-a.example.com:81` → HTTP 000（不通）
- 本机 `127.0.0.1:81` → 无监听
- VPN 内 `10.10.71.10:81` → HTTP 200

同机多套不冲突：`listen 10.10.71.10:81` 与 `listen 10.10.72.10:82` 可并存（71 配 81，72 配 82）。

## 使用

```bash
# 1. 生成页面（中英双语，5 秒自动刷新）
python3 gen_status.py \
  --template templates/index.html.tpl \
  --output ./html/index.html \
  --host legacy.example.com \
  --vpn-ip 10.10.71.10 \
  --gateway 10.10.71.1 \
  --ping-ms 5.4 --loss 0 \
  --rx "23 KB / 212 pkts" --tx "68 KB / 218 pkts" \
  --containers '[{"name":"vpn-client-a","status":"UP"}]'

# 2. nginx 配置见 examples/nginx.example.conf
# 3. 用 systemd 每 5 秒重生成（见 examples/），Restart=always
```

## 踩坑提醒

- 用 **f-string/模板渲染**，不要用 `%` 格式化 HTML（CSS 里的 `%` 会转义出错）
- 用 **systemd 托管**生成进程，别用 nohup（易掉）
- 原子替换输出文件（先写 `.tmp` 再 `os.replace`），避免浏览器读到半成品
- openvpn-client 镜像 `-e` 模式必须四个变量全设：`ALLOWED_SUBNETS` / `AUTH_SECRET` / `CONFIG_FILE` / `KILL_SWITCH`
- 做 B 套副本时，sed 批量替换容易把路径改成 `-b-b`，务必 `py_compile` + grep 关键行

## 文件

- `gen_status.py` — 页面生成器
- `templates/index.html.tpl` — 中英双语模板
- `examples/nginx.example.conf` — 仅绑 VPN IP 的 nginx 配置
- `examples/vpn-status.service` — systemd 单元
- `examples/docker-compose.example.yml` — 客户端容器示例

## License

MIT
