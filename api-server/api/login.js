export default function handler(req, res) {
  if (req.method === 'POST') {
    const { username, password } = req.body;

    if (username === 'deman' && password === '123456') {
      res.status(200).json({ login_info: { user: username } });
    } else {
      res.status(401).json({ error: 'invalid login' });
    }
  } else {
    res.status(405).json({ error: 'Method Not Allowed' });
  }
}
