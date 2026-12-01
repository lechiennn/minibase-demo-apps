const http = require('node:http');

const port = process.env.PORT || 3000;

http
  .createServer((req, res) => {
    console.log(req.method, req.url);
    if (req.url === '/crash') {
      console.error('crash requested');
      process.exit(1);
    }
    res.setHeader('Content-Type', 'text/plain; charset=utf-8');
    res.end(`Hello from Node.js\nMESSAGE=${process.env.MESSAGE || ''}\n`);
  })
  .listen(port, () => console.log('listening on port', port));
