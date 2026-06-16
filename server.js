const app = require('./api/index');

const PORT = process.env.PORT || 8000;

app.listen(PORT, () => {
  console.log(`===================================================`);
  console.log(`Portfolio server is running at http://localhost:${PORT}`);
  console.log(`Serving static files from: ${__dirname}`);
  console.log(`===================================================`);
});
