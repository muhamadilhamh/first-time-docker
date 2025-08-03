// Mengimpor modul Express.js
const express = require('express');
const app = express(); // Membuat instance aplikasi Express

// Menentukan port untuk server
const port = 3000;

// Membuat route untuk root URL ("/")
// Ketika ada permintaan HTTP GET ke "/", fungsi callback ini akan dieksekusi
app.get('/', (req, res) => {
  res.send('Hello World dari Express.js!'); // Mengirimkan respons teks
});

// Contoh route lain:
app.get('/api/greeting', (req, res) => {
    res.send('Salam dari API Express!');
});

// Server mulai mendengarkan di port yang ditentukan
app.listen(port, () => {
  console.log(`Aplikasi Express berjalan di http://localhost:${port}/`);
  console.log('Buka browser Anda dan kunjungi alamat di atas.');
  console.log('Atau coba http://localhost:3000/api/greeting');
});