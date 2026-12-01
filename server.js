const express = require("express");
const cors = require("cors");
const fs = require("fs");
const path = require("path");

const app = express();
const PORT = 3000;

app.use(cors());
app.use(express.json());
app.use(express.static(path.join(__dirname, "public")));

const arquivoJson = path.join(__dirname, "data", "pessoas.json");

function carregarDados() {
  return JSON.parse(fs.readFileSync(arquivoJson, "utf8"));
}

function salvarDados(dados) {
  fs.writeFileSync(arquivoJson, JSON.stringify(dados, null, 2), "utf8");
}

app.get("/api/pessoas", (req, res) => {
  res.json(carregarDados());
});

app.get("/api/pessoas/:id", (req, res) => {
  const pessoas = carregarDados();
  const pessoa = pessoas.find(p => p.Id === parseInt(req.params.id));

  if (!pessoa) {
    return res.status(404).json({ mensagem: "Pessoa não encontrada" });
  }

  res.json(pessoa);
});

app.post("/api/pessoas", (req, res) => {
  const pessoas = carregarDados();
  const novoId = pessoas.length > 0
    ? Math.max(...pessoas.map(p => p.Id)) + 1
    : 1;

  const novaPessoa = { Id: novoId, ...req.body };
  pessoas.push(novaPessoa);
  salvarDados(pessoas);

  res.status(201).json(novaPessoa);
});

app.put("/api/pessoas/:id", (req, res) => {
  const pessoas = carregarDados();
  const index = pessoas.findIndex(p => p.Id === parseInt(req.params.id));

  if (index === -1) {
    return res.status(404).json({ mensagem: "Pessoa não encontrada" });
  }

  pessoas[index] = { Id: parseInt(req.params.id), ...req.body };
  salvarDados(pessoas);

  res.json(pessoas[index]);
});

app.delete("/api/pessoas/:id", (req, res) => {
  let pessoas = carregarDados();
  const pessoa = pessoas.find(p => p.Id === parseInt(req.params.id));

  if (!pessoa) {
    return res.status(404).json({ mensagem: "Pessoa não encontrada" });
  }

  pessoas = pessoas.filter(p => p.Id !== parseInt(req.params.id));
  salvarDados(pessoas);

  res.json({ mensagem: "Pessoa removida com sucesso" });
});

app.listen(PORT, () => {
  console.log(`Servidor iniciado em http://localhost:${PORT}`);
});
