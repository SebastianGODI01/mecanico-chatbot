const chat = document.getElementById("chat");
const form = document.getElementById("form");
const input = document.getElementById("input");
const clearBtn = document.getElementById("clear");

function addMessage(role, text) {
  const div = document.createElement("div");
  div.className = `msg ${role}`;
  div.textContent = `${role === "user" ? "Tú" : "Bot"}: ${text}`;
  chat.appendChild(div);
  chat.scrollTop = chat.scrollHeight;
}

async function loadHistory() {
  const res = await fetch("/api/history");
  const data = await res.json();
  chat.innerHTML = "";

  if (!data.messages || data.messages.length === 0) {
    addMessage(
      "assistant",
      "Hola 👋 Describe el problema del auto y te guío con un diagnóstico inicial.\n" +
      "Puedes usar los botones de arriba o escribir tu síntoma."
    );
    return;
  }

  for (const m of data.messages) addMessage(m.role, m.content);
  chat.scrollTop = chat.scrollHeight;
}

async function sendMessage(text) {
  addMessage("user", text);

  const res = await fetch("/api/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message: text }),
  });

  const data = await res.json();
  addMessage("assistant", data.reply || "Error: no se recibió respuesta.");
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const text = input.value.trim();
  if (!text) return;

  input.value = "";
  await sendMessage(text);
  input.focus();
});

// Botones rápidos
document.querySelectorAll(".chip[data-text]").forEach((btn) => {
  btn.addEventListener("click", async () => {
    const text = btn.getAttribute("data-text");
    await sendMessage(text);
    input.focus();
  });
});

// Limpiar historial real
clearBtn?.addEventListener("click", async () => {
  await fetch("/api/clear", { method: "POST" });
  await loadHistory();
});

loadHistory();



