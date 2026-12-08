// src/services/api.js
import axios from "axios";

// Cliente HTTP conectado a la API REST de Django
const api = axios.create({
  baseURL: "http://127.0.0.1:8000/api/",
  withCredentials: true,
  headers: {
    "Content-Type": "application/json",
  },
});

export default api;