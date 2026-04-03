const express = require('express');
const cors = require('cors');

const app = express();
app.use(cors());

app.get('/api/health', (req, res) => {
  res.json({ status: 'healthy', timestamp: new Date() });
});

app.post('/api/process', (req, res) => {
  const data = req.body;
  const result = data.value * 2;
  res.json({ original: data.value, processed: result });
});

app.listen(3000, () => console.log('Server running on port 3000'));