import os
from flask import Flask, render_template_string, request

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Happy Birthday {{ name }}!</title>
<style>
  body { margin:0; min-height:100vh; overflow:hidden; display:grid; place-items:center;
         background:#14143a; color:#fff; font-family:Georgia,serif; text-align:center; }
  canvas { position:fixed; inset:0; }
  main { position:relative; padding:24px; }
  h1 { font-size:clamp(2.5rem,10vw,5rem); color:#ffd23f; margin:0 0 16px; }
  .cake { font-size:6rem; }
  p { font-size:1.3rem; }
</style>
</head>
<body>
<canvas id="sky"></canvas>
<main>
  <div class="cake">🎂</div>
  <h1>Happy Birthday, {{ name }}!</h1>
  <p>May your year be full of joy, health and big wins.</p>
</main>
<script>
const c = document.getElementById("sky"), x = c.getContext("2d");
let dots = [];
function resize() { c.width = innerWidth; c.height = innerHeight; }
addEventListener("resize", resize);
resize();

function firework() {
  const cx = Math.random() * c.width, cy = Math.random() * c.height * 0.6;
  const color = `hsl(${Math.random() * 360},100%,65%)`;
  for (let i = 0; i < 70; i++) {
    const a = Math.random() * 6.283, s = Math.random() * 5;
    dots.push({x: cx, y: cy, vx: Math.cos(a) * s, vy: Math.sin(a) * s, life: 80, color});
  }
}

function draw() {
  x.clearRect(0, 0, c.width, c.height);
  dots = dots.filter(d => d.life-- > 0);
  for (const d of dots) {
    d.x += d.vx; d.y += d.vy; d.vy += 0.04;
    x.globalAlpha = d.life / 80;
    x.fillStyle = d.color;
    x.fillRect(d.x, d.y, 3, 3);
  }
  requestAnimationFrame(draw);
}
setInterval(firework, 600);
draw();
</script>
</body>
</html>
"""


@app.route("/")
def home():
    name = request.args.get("name", "Friend")[:40]
    return render_template_string(PAGE, name=name)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))