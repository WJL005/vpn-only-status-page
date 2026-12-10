<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta http-equiv="refresh" content="5">
<title>VPN status / VPN 状态</title>
<style>
body{font-family:system-ui,sans-serif;margin:2rem;max-width:900px}
h1{font-size:1.4rem}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:1rem}
.card{border:1px solid #ccc;border-radius:8px;padding:1rem}.k{color:#666;font-size:.85rem}
.v{font-size:1.3rem;font-weight:600}.up{color:#0a0}.down{color:#c00}
li{margin:.4rem 0}footer{margin-top:2rem;color:#666;font-size:.85rem}
</style>
</head>
<body>
<h1>VPN tunnel status / VPN 隧道状态</h1>
<p>Host {{HOST}} - VPN-only page on {{VPN_IP}}</p>
<div class="grid">
  <div class="card"><div class="k">Tunnel / 隧道</div><div class="v">CONNECTED</div></div>
  <div class="card"><div class="k">Interface / 接口</div><div class="v">{{TUNNEL_IP}}</div></div>
  <div class="card"><div class="k">Gateway / 网关</div><div class="v">{{GATEWAY}}</div></div>
  <div class="card"><div class="k">Latency / 延迟</div><div class="v">{{PING_MS}} ms / {{LOSS}}% loss</div></div>
  <div class="card"><div class="k">RX / 接收</div><div class="v">{{RX}}</div></div>
  <div class="card"><div class="k">TX / 发送</div><div class="v">{{TX}}</div></div>
</div>
<h2>Containers / 容器</h2>
<ul>{{CONTAINERS}}</ul>
<footer>Only reachable from inside the VPN / 仅在 VPN 内可访问 - auto refresh 5s / 5 秒自动刷新</footer>
</body>
</html>
