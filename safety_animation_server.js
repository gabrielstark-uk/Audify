
const http = require('http');
const server = http.createServer((req, res) => {
    if (req.url === '/safety-animation') {
        res.writeHead(200, {'Content-Type': 'text/html'});
        res.end(`
<!DOCTYPE html>
<html>
<head><title>Safety Protocol Animation</title></head>
<body style="margin:0;background:#000;overflow:hidden;">
<canvas id="canvas"></canvas>
<script>
const canvas = document.getElementById('canvas');
const ctx = canvas.getContext('2d');
canvas.width = window.innerWidth;
canvas.height = window.innerHeight;

function animate() {
    ctx.fillStyle = 'rgba(0, 0, 0, 0.1)';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    
    const centerX = canvas.width / 2;
    const centerY = canvas.height / 2;
    const time = Date.now() / 1000;
    
    for (let i = 0; i < 50; i++) {
        const angle = (i / 50) * Math.PI * 2;
        const radius = 200 + Math.sin(time + i * 0.1) * 50;
        const x = centerX + Math.cos(angle) * radius;
        const y = centerY + Math.sin(angle) * radius;
        
        ctx.beginPath();
        ctx.arc(x, y, 3, 0, Math.PI * 2);
        ctx.fillStyle = 'hsl(' + (time * 50 + i * 10) + ', 100%, 50%)';
        ctx.fill();
    }
    
    requestAnimationFrame(animate);
}
animate();
</script>
</body>
</html>
        `);
    } else {
        res.writeHead(404);
        res.end('Not Found');
    }
});

server.listen(3011, () => {
    console.log('JavaScript Safety Animation Server: ACTIVE on port 3011');
});
