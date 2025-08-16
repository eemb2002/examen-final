const BACKEND_URL = (window.BACKEND_URL) || "http://localhost:8000";

const tbody = document.querySelector("#tablaProyectos tbody");
const btnAgregar = document.getElementById("btnAgregar");
const btnEjemplo = document.getElementById("btnEjemplo");
const btnLimpiar = document.getElementById("btnLimpiar");
const btnCalcular = document.getElementById("btnCalcular");
const alerta = document.getElementById("alerta");
const resultadosDiv = document.getElementById("resultados");

let chart;

function fila(nombre = "", costo = "", ganancia = "") {
  const tr = document.createElement("tr");
  tr.innerHTML = `
    <td><input class="form-control" placeholder="Ej: A" value="${nombre}"></td>
    <td style="max-width: 160px;"><input type="number" min="0" class="form-control" placeholder="Ej: 2000" value="${costo}"></td>
    <td style="max-width: 160px;"><input type="number" min="0" class="form-control" placeholder="Ej: 1500" value="${ganancia}"></td>
    <td class="text-end"><button class="btn btn-sm btn-danger">✕</button></td>
  `;
  tr.querySelector("button").addEventListener("click", () => tr.remove());
  tbody.appendChild(tr);
}

function limpiarTabla() {
  tbody.innerHTML = "";
  resultadosDiv.innerHTML = '<p class="text-muted mb-0">Aún no hay resultados.</p>';
  if (chart) { chart.destroy(); chart = null; }
  ocultarAlerta();
}

function mostrarAlerta(tipo, mensaje) {
  alerta.className = `alert alert-${tipo}`;
  alerta.textContent = mensaje;
  alerta.classList.remove("d-none");
}
function ocultarAlerta() {
  alerta.classList.add("d-none");
}

btnAgregar.addEventListener("click", () => fila());
btnLimpiar.addEventListener("click", limpiarTabla);

btnEjemplo.addEventListener("click", () => {
  limpiarTabla();
  document.getElementById("capacidad").value = 10000;
  fila("A", 2000, 1500);
  fila("B", 4000, 3500);
  fila("C", 5000, 4000);
  fila("D", 3000, 2500);
});

btnCalcular.addEventListener("click", async () => {
  ocultarAlerta();
  const capacidad = parseInt(document.getElementById("capacidad").value || "0", 10);
  const filas = Array.from(tbody.querySelectorAll("tr"));
  const objetos = filas.map(tr => {
    const [n, c, g] = tr.querySelectorAll("input");
    return {
      nombre: n.value.trim(),
      peso: Number(c.value),
      ganancia: Number(g.value),
    };
  }).filter(o => o.nombre !== "");

  if (isNaN(capacidad) || capacidad < 0) {
    mostrarAlerta("warning", "La capacidad debe ser un número >= 0.");
    return;
  }
  if (objetos.length === 0) {
    mostrarAlerta("warning", "Agrega al menos un proyecto.");
    return;
  }

  try {
    const r = await fetch(`${BACKEND_URL}/optimizar`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ capacidad, objetos }),
    });
    if (!r.ok) {
      const err = await r.json();
      throw new Error(err.detail || "Error al llamar al backend.");
    }
    const data = await r.json();
    renderResultados(data, objetos);
  } catch (e) {
    mostrarAlerta("danger", e.message);
  }
});

function renderResultados(data, objetos) {
  const { seleccionados, ganancia_total, peso_total } = data;

  // Tabla de resultados
  const rows = seleccionados.map(n => `<span class="badge text-bg-primary me-1">${n}</span>`).join("");

  resultadosDiv.innerHTML = `
    <div class="table-responsive">
      <table class="table">
        <tbody>
          <tr><th>Seleccionados</th><td>${rows || "<em>Ninguno</em>"}</td></tr>
          <tr><th>Ganancia total</th><td>${ganancia_total}</td></tr>
          <tr><th>Peso total</th><td>${peso_total}</td></tr>
        </tbody>
      </table>
    </div>
  `;

  // Gráfico opcional: Costos y Ganancias por proyecto
  const labels = objetos.map(o => o.nombre);
  const costos = objetos.map(o => o.peso);
  const ganancias = objetos.map(o => o.ganancia);

  const ctx = document.getElementById("grafico");
  if (chart) chart.destroy();
  chart = new Chart(ctx, {
    type: "bar",
    data: {
      labels,
      datasets: [
        { label: "Costo", data: costos },
        { label: "Ganancia", data: ganancias },
      ],
    },
    options: {
      responsive: true,
      plugins: {
        legend: { position: "top" },
        title: { display: false },
      },
      scales: {
        y: { beginAtZero: true }
      }
    },
  });
}

// Estado inicial
btnEjemplo.click();
