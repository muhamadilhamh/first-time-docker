package com.example.demo; // Pastikan nama paket sesuai dengan proyek Anda

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController // Anotasi ini menandakan bahwa kelas ini adalah REST Controller
public class HelloController {

    // Metode ini akan menangani permintaan HTTP GET ke alamat root ("/")
    @GetMapping("/")
    public String helloWorld() {
        return "Hello World"; // Ini adalah teks yang akan ditampilkan di web
    }

    // Anda juga bisa menambahkan endpoint lain, contoh:
    @GetMapping("/greeting")
    public String greeting() {
        return "Greetings from Spring Boot!";
    }
}