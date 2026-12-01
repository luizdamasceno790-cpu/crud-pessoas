from docx import Document
from docx.shared import Inches
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from PIL import Image
from pathlib import Path

base = Path(r"c:\Users\1651358\Downloads\Prova Back-end\crud-pessoas")
ev = base / "evidencias"
out = base / "Relatorio_Atividade_Prática.docx"
pdf = base / "Relatorio_Atividade_Prática.pdf"

nome = "Luiz Felipe de Souza Damasceno"
matricula = "916940"

# Documento Word
doc = Document()
doc.add_heading("Relatório da Atividade Prática Avaliativa", 0)
doc.add_paragraph("Disciplina: Desenvolvimento de Interface Web – BackEnd")
doc.add_paragraph("Curso: Análise e Desenvolvimento de Sistemas")
doc.add_paragraph(f"Aluno: {nome}")
doc.add_paragraph(f"Matrícula: {matricula}")

doc.add_heading("1. Registro de início", 1)
doc.add_paragraph("Data: 01/12/2026\nHora: 19:30")

doc.add_heading("2. Script e execução", 1)
doc.add_paragraph("Aplicação CRUD criada em Node.js, Express.js e armazenamento em arquivo JSON.")
doc.add_paragraph("Servidor: http://localhost:3000")

doc.add_heading("3. Dados originais", 1)
doc.add_paragraph("Foram preservados os cinco registros originais fornecidos no roteiro.")

doc.add_heading("4. Cadastros realizados", 1)
doc.add_paragraph("Foram cadastradas 10 pessoas, correspondentes ao último dígito 0 da matrícula, com iniciais LFSD.")
for i in range(6, 16):
    p = ev / f"cadastro-{i}.png"
    doc.add_heading(f"Cadastro {i - 5}", 2)
    if p.exists():
        doc.add_picture(str(p), width=Inches(6.5))

doc.add_heading("5. Listagem após os cadastros", 1)
if (ev / "listagem-final.png").exists():
    doc.add_picture(str(ev / "listagem-final.png"), width=Inches(6.5))

doc.add_heading("6. Alteração do antepenúltimo registro", 1)
doc.add_paragraph("Registro alterado: ID 13.")
doc.add_paragraph("Antes: Lara Francisca Souza Delgado")
doc.add_paragraph("Depois: LXrX FrXnciscX SouzX DelgXdo")
for nome_imagem in ["antepenultimo-antes.png", "antepenultimo-alteracao-real.png", "antepenultimo-depois-real.png"]:
    p = ev / nome_imagem
    if p.exists():
        doc.add_picture(str(p), width=Inches(6.5))

doc.add_heading("7. Exclusão do sexto registro", 1)
doc.add_paragraph("Registro excluído: ID 6 — Luiz Felipe Santos Damasceno.")
for nome_imagem in ["exclusao-sexto-antes.png", "exclusao-sexto-depois.png"]:
    p = ev / nome_imagem
    if p.exists():
        doc.add_picture(str(p), width=Inches(6.5))

doc.add_heading("8. Registro de encerramento", 1)
doc.add_paragraph("Data e hora: 01/12/2026 às 20:10:03")

doc.save(out)

# PDF completo
c = canvas.Canvas(str(pdf), pagesize=A4)
page_w, page_h = A4
margin = 36

def title(text):
    c.setFont("Helvetica-Bold", 16)
    c.drawString(margin, page_h - 45, text)
    c.setFont("Helvetica", 10)

def line(text, y):
    c.drawString(margin, y, text)

def image_page(path):
    c.showPage()
    img = Image.open(path)
    iw, ih = img.size
    max_w = page_w - 2 * margin
    max_h = page_h - 2 * margin - 20
    scale = min(max_w / iw, max_h / ih)
    w, h = iw * scale, ih * scale
    x = (page_w - w) / 2
    y = (page_h - h) / 2
    c.drawImage(ImageReader(img), x, y, w, h)

title("Relatório da Atividade Prática Avaliativa")
y = page_h - 80
for text in [f"Aluno: {nome}", f"Matrícula: {matricula}", "Disciplina: DIWBE", "Curso: ADS", "Início: 01/12/2026 às 19:30", "Encerramento: 01/12/2026 às 20:10:03"]:
    line(text, y); y -= 18
c.showPage()

# Dados originais e cadastros
title("Dados originais e cadastro")
y = page_h - 80
line("Cinco registros originais preservados.", y); y -= 18
line("Total cadastrado por matrícula final 0: 10 pessoas.", y); y -= 18
line("Iniciais exigidas: LFSD.", y)

for i in range(6, 16):
    p = ev / f"cadastro-{i}.png"
    if p.exists(): image_page(p)

for name in ["listagem-final.png", "antepenultimo-antes.png", "antepenultimo-alteracao-real.png", "antepenultimo-depois-real.png", "exclusao-sexto-antes.png", "exclusao-sexto-depois.png"]:
    p = ev / name
    if p.exists(): image_page(p)

c.save()
print(out)
print(pdf)
