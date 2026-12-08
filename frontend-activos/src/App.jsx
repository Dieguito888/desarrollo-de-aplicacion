// src/App.jsx
import { useEffect, useState } from "react";
import api from "./services/api";

function App() {
  // Estados para guardar los datos recibidos desde Django REST Framework
  const [activos, setActivos] = useState([]);
  const [prestamos, setPrestamos] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    // Solicita en paralelo el listado de activos y préstamos
    async function cargarDatos() {
      try {
        const [resActivos, resPrestamos] = await Promise.all([
          api.get("activos/"),
          api.get("prestamos/"),
        ]);
        setActivos(resActivos.data);
        setPrestamos(resPrestamos.data);
      } catch (err) {
        setError("No se pudo conectar con el backend en http://127.0.0.1:8000/api/");
      }
    }

    cargarDatos();
  }, []);

  return (
    <main style={{ padding: "2rem", fontFamily: "sans-serif", maxWidth: "800px" }}>
      <h1>Sistema de Control de Activos y Préstamos</h1>
      {error && <p style={{ color: "crimson" }}>{error}</p>}

      <section>
        <h2>Activos ({activos.length})</h2>
        {activos.length === 0 ? (
          <p>No hay activos registrados todavía.</p>
        ) : (
          <ul>
            {activos.map((activo) => (
              <li key={activo.id}>
                <strong>{activo.codigo_inventario}</strong> — {activo.nombre} ({activo.estado})
              </li>
            ))}
          </ul>
        )}
      </section>

      <section style={{ marginTop: "1.5rem" }}>
        <h2>Préstamos ({prestamos.length})</h2>
        {prestamos.length === 0 ? (
          <p>No hay préstamos registrados todavía.</p>
        ) : (
          <ul>
            {prestamos.map((prestamo) => (
              <li key={prestamo.id}>
                Préstamo #{prestamo.id} — Estado: <strong>{prestamo.estado}</strong>
              </li>
            ))}
          </ul>
        )}
      </section>
    </main>
  );
}

export default App;